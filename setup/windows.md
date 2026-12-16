# Windows setup

Assumptions: Windows PC, 16 GB RAM, NVIDIA GPU, Android Studio installed.

## 1. Create environment

```powershell
mkdir MiniVLM
cd MiniVLM
py -3.11 -m venv .venv
.\.venv\Scripts\Activate.ps1
python -m pip install --upgrade pip
```

If activation is blocked, use process-scoped policy: `Set-ExecutionPolicy -Scope Process -ExecutionPolicy Bypass`.

## 2. Install PyTorch
Use https://pytorch.org/get-started/locally/ and select Windows, Pip, Python and the CUDA build compatible with your driver. Copy the generated command; do not guess wheel versions.

Verify:

```powershell
python -c "import torch; print(torch.__version__); print('CUDA:', torch.cuda.is_available()); print(torch.cuda.get_device_name(0) if torch.cuda.is_available() else 'CPU only')"
```

CPU is sufficient for the first tiny-network lesson.

## 3. Install learning dependencies

```powershell
pip install transformers accelerate pillow safetensors
```

Follow the current model card for additional version requirements.

## 4. Verify ADB
In Android Studio SDK Manager install Android SDK Platform-Tools, then run `adb version` and `adb devices`. Enable USB debugging and accept the phone authorization prompt.

## 5. Diagnostic

```powershell
python -c "import torch, transformers; from PIL import Image; print(torch.__version__, transformers.__version__, torch.cuda.is_available())"
```
Save the output for troubleshooting.
