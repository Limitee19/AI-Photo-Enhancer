from setuptools import setup
from torch.utils.cpp_extension import BuildExtension, CUDAExtension
import os

# Ensure we are in the right directory or valid paths
abs_path = os.path.dirname(os.path.abspath(__file__))

setup(
    name='cuda_preprocess',
    ext_modules=[
        CUDAExtension(
            name='cuda_preprocess',
            sources=[
                os.path.join(abs_path, 'cuda_preprocess.cpp'),
                os.path.join(abs_path, 'cuda_preprocess.cu'),
            ],
        )
    ],
    cmdclass={
        'build_ext': BuildExtension
    }
)
