# Hardware compatibility report

## Observed

| Item | Result |
|---|---|
| OS | Windows 10 Home Single Language, build 26300.9974 |
| Python | 3.11.9, isolated at `D:\VLM\.venv` |
| GPU | NVIDIA GeForce GTX 1650, 4,096 MiB VRAM |
| Driver | 462.30 |
| PyTorch | 2.5.1+cu118; CUDA runtime 11.8; CUDA available: true |
| Model | SmolVLM-500M-Instruct, 0.5B parameters |

The CUDA 11.8 release notes specify Windows driver >=452.39, so 462.30 is
compatible. The CUDA Toolkit was not installed. The model card reports about
1.23 GB GPU RAM for one image; the local test peaked at 1,110.85 MB after
reducing image preprocessing to a 512-pixel longest edge. The default higher
resolution caused an OOM, so the lower resolution is intentional.

Disk free-space counters were unavailable to the restricted inspection process;
the model download occupied approximately 6.90 GB because the repository also
contains ONNX and quantized variants. Keep several GB free before future model
downloads.

## Fallback

`run_smollvm_inference.py --cpu` selects float32 CPU inference. For GPU memory
pressure, reduce `size={"longest_edge": 512}` further or lower
`max_new_tokens`; do not change drivers just to solve this model's VRAM issue.

References: [PyTorch previous versions](https://pytorch.org/get-started/previous-versions/),
[CUDA 11.8 release notes](https://docs.nvidia.com/cuda/archive/11.8.0/cuda-toolkit-release-notes/),
[SmolVLM model card](https://huggingface.co/HuggingFaceTB/SmolVLM-500M-Instruct).
