# Practical VLM Learning Project

This repository is a hands-on course for understanding Vision-Language Models (VLMs),
starting with laptop inference and progressing toward Android deployment.

## Initial model
- Hugging Face model: `HuggingFaceTB/SmolVLM-500M-Instruct`

## Learning path
1. Inference fundamentals
2. Image preprocessing
3. Vision encoder
4. Text tokenization
5. Multimodal fusion
6. Transformer inference
7. Text generation and decoding
8. End-to-end SmolVLM inference
9. Profiling and optimization
10. Export and deployment

## Project layout
- `models/` - model files and local checkpoints (not committed to Git)
- `assets/sample_images/` - test images
- `lessons/` - lesson notes and runnable code
- `android/` - Android deployment work
- `experiments/` - experiments and benchmarks
- `outputs/` - generated outputs and logs

## Verified setup on this machine

The environment was installed and tested on Windows 10 build 26300 with a
GeForce GTX 1650 (4 GB) and NVIDIA driver 462.30. The selected build is
`torch==2.5.1+cu118`; CUDA 11.8 is compatible with this driver and no CUDA
Toolkit installation is required. See `setup_logs/` for command logs.

Use the project interpreter directly:

```powershell
& D:\VLM\.venv\Scripts\python.exe D:\VLM\verify_environment.py
& D:\VLM\.venv\Scripts\python.exe D:\VLM\experiments\run_smollvm_inference.py
```

The model is stored in `models/SmolVLM-500M-Instruct`. The tested GPU path uses
512-pixel longest-edge preprocessing and falls back to CPU with `--cpu` when
needed. The sample image is `assets/sample_images/synthetic_objects.png` and
the verified result is in `outputs/smollvm_inference_result.json`.

PyTorch reference: https://pytorch.org/get-started/previous-versions/
