import sys

print(f"Python version: {sys.version}")

try:
    import torch
    print(f"PyTorch version: {torch.__version__}")
    print(f"CUDA available: {torch.cuda.is_available()}")

    if torch.cuda.is_available():
        print(f"GPU: {torch.cuda.get_device_name(0)}")
        print(f"CUDA runtime reported by PyTorch: {torch.version.cuda}")
    else:
        print("No CUDA GPU detected by this PyTorch installation.")
        print("Check your NVIDIA driver and install a CUDA-enabled PyTorch build.")
except ImportError:
    print("PyTorch is not installed yet.")
    print("Install the correct build from https://pytorch.org/get-started/locally/")
