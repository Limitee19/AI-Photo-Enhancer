#include <torch/extension.h>
#include <cuda.h>
#include <cuda_runtime.h>
#include <vector>

// Helper for kernel launch
#define THREADS_PER_BLOCK 256

// ------------------------------------------------------------------
// Resize Kernel (Nearest Neighbor for simplicity & speed in this demo)
// ------------------------------------------------------------------
__global__ void resize_kernel(
    const float* __restrict__ input,
    float* __restrict__ output,
    int batch, int channels, int in_h, int in_w,
    int out_h, int out_w,
    float scale_h, float scale_w
) {
    const int index = blockIdx.x * blockDim.x + threadIdx.x;
    const int total_elements = batch * channels * out_h * out_w;

    if (index < total_elements) {
        // Calculate output coordinates
        int w_out = index % out_w;
        int h_out = (index / out_w) % out_h;
        int c = (index / (out_w * out_h)) % channels;
        int b = index / (out_w * out_h * channels);

        // Map to input coordinates (Nearest Neighbor)
        int h_in = min((int)(h_out * scale_h), in_h - 1);
        int w_in = min((int)(w_out * scale_w), in_w - 1);

        // Calculate indices
        int input_idx = ((b * channels + c) * in_h + h_in) * in_w + w_in;
        int output_idx = index; // ((b * channels + c) * out_h + h_out) * out_w + w_out

        output[output_idx] = input[input_idx];
    }
}

torch::Tensor resize_cuda(torch::Tensor input, int new_width, int new_height) {
    auto batch = input.size(0);
    auto channels = input.size(1);
    auto in_h = input.size(2);
    auto in_w = input.size(3);

    auto output = torch::zeros({batch, channels, new_height, new_width}, input.options());

    const int total_elements = batch * channels * new_height * new_width;
    const int blocks = (total_elements + THREADS_PER_BLOCK - 1) / THREADS_PER_BLOCK;

    float scale_h = (float)in_h / new_height;
    float scale_w = (float)in_w / new_width;

    resize_kernel<<<blocks, THREADS_PER_BLOCK>>>(
        input.data_ptr<float>(),
        output.data_ptr<float>(),
        batch, channels, in_h, in_w,
        new_height, new_width,
        scale_h, scale_w
    );

    return output;
}

// ------------------------------------------------------------------
// Normalization Kernel
// ------------------------------------------------------------------
__global__ void normalize_kernel(
    float* __restrict__ image,
    int total_elements,
    int channels, int height, int width,
    const float* __restrict__ mean,
    const float* __restrict__ std
) {
    const int index = blockIdx.x * blockDim.x + threadIdx.x;

    if (index < total_elements) {
        // Find which channel this pixel belongs to
        // Index mapping: b, c, h, w. We assume standard layout.
        // Simplified: just mod by channel size chunk if 1 batch?
        // Correct logic for NCHW:
        int hw = height * width;
        int c = (index / hw) % channels;

        image[index] = (image[index] - mean[c]) / std[c];
    }
}

torch::Tensor normalize_cuda(torch::Tensor input, std::vector<float> mean_vec, std::vector<float> std_vec) {
    auto output = input.clone(); // In-place or clone
    int batch = input.size(0);
    int channels = input.size(1);
    int height = input.size(2);
    int width = input.size(3);
    int total_elements = batch * channels * height * width;

    // Move mean/std to GPU
    auto options = torch::TensorOptions().dtype(torch::kFloat32).device(input.device());
    torch::Tensor mean_tensor = torch::tensor(mean_vec, options);
    torch::Tensor std_tensor = torch::tensor(std_vec, options);

    const int blocks = (total_elements + THREADS_PER_BLOCK - 1) / THREADS_PER_BLOCK;

    normalize_kernel<<<blocks, THREADS_PER_BLOCK>>>(
        output.data_ptr<float>(),
        total_elements,
        channels, height, width,
        mean_tensor.data_ptr<float>(),
        std_tensor.data_ptr<float>()
    );

    return output;
}

// ------------------------------------------------------------------
// Simple Filter Kernel (Box Blur)
// ------------------------------------------------------------------
__global__ void filter_kernel(
    const float* __restrict__ input,
    float* __restrict__ output,
    int batch, int channels, int height, int width,
    int kernel_size
) {
    const int index = blockIdx.x * blockDim.x + threadIdx.x;
    const int total_elements = batch * channels * height * width;

    if (index < total_elements) {
        int w = index % width;
        int h = (index / width) % height;
        int c = (index / (width * height)) % channels;
        int b = index / (width * height * channels);

        float sum = 0.0f;
        int count = 0;
        int offset = kernel_size / 2;

        for (int kh = -offset; kh <= offset; ++kh) {
            for (int kw = -offset; kw <= offset; ++kw) {
                int cur_h = h + kh;
                int cur_w = w + kw;

                if (cur_h >= 0 && cur_h < height && cur_w >= 0 && cur_w < width) {
                    int input_idx = ((b * channels + c) * height + cur_h) * width + cur_w;
                    sum += input[input_idx];
                    count++;
                }
            }
        }

        output[index] = sum / count;
    }
}

torch::Tensor filter_cuda(torch::Tensor input, int kernel_size) {
    auto output = torch::zeros_like(input);
    int batch = input.size(0);
    int channels = input.size(1);
    int height = input.size(2);
    int width = input.size(3);
    int total_elements = batch * channels * height * width;

    const int blocks = (total_elements + THREADS_PER_BLOCK - 1) / THREADS_PER_BLOCK;

    filter_kernel<<<blocks, THREADS_PER_BLOCK>>>(
        input.data_ptr<float>(),
        output.data_ptr<float>(),
        batch, channels, height, width,
        kernel_size
    );

    return output;
}
