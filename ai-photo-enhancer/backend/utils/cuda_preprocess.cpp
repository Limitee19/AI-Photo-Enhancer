#include <torch/extension.h>
#include <vector>

// CUDA forward declarations
torch::Tensor resize_cuda(torch::Tensor input, int new_width, int new_height);
torch::Tensor normalize_cuda(torch::Tensor input, std::vector<float> mean, std::vector<float> std);
torch::Tensor filter_cuda(torch::Tensor input, int kernel_size);

// C++ interface
#define CHECK_CUDA(x) TORCH_CHECK(x.device().is_cuda(), #x " must be a CUDA tensor")
#define CHECK_CONTIGUOUS(x) TORCH_CHECK(x.is_contiguous(), #x " must be contiguous")
#define CHECK_INPUT(x) CHECK_CUDA(x); CHECK_CONTIGUOUS(x)

torch::Tensor resize(torch::Tensor input, int new_width, int new_height) {
    CHECK_INPUT(input);
    return resize_cuda(input, new_width, new_height);
}

torch::Tensor normalize(torch::Tensor input, std::vector<float> mean, std::vector<float> std) {
    CHECK_INPUT(input);
    return normalize_cuda(input, mean, std);
}

torch::Tensor filter(torch::Tensor input, int kernel_size) {
    CHECK_INPUT(input);
    return filter_cuda(input, kernel_size);
}

PYBIND11_MODULE(TORCH_EXTENSION_NAME, m) {
    m.def("resize", &resize, "CUDA Image Resize");
    m.def("normalize", &normalize, "CUDA Image Normalization");
    m.def("filter", &filter, "CUDA Image Filter (Box Blur)");
}
