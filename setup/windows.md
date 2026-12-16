# Windows development setup

This guide assumes Windows PowerShell, 16 GB PC RAM, an NVIDIA GPU, and Android Studio already installed.

## 1. Create a workspace

```powershell
mkdir MiniVLM
cd MiniVLM
mkdir lesson_01, lessons, android
py -3.11 -m venv .venv
.\.venv\Scripts\Activate.ps1
python -m pip install --upgrade pip
```

If PowerShell blocks activation, use a process-scoped execution policy:

```powershell
Set-ExecutionPolicy -Scope Process -ExecutionPolicy Bypass
.\.venv\Scripts\Activate.ps1
```

## 2. Install PyTorch

Use the official selector at https://pytorch.org/get-started/locally/ and choose Windows, Pip, Python, and the CUDA build matching the currently supported driver. Copy the generated command; do not guess a CUDA wheel version.

Verify:

```powershell
python -c "import torch; print(torch.__version__); print('CUDA available:', torch.cuda.is_available()); print(torch.cuda.get_device_name(0) if torch.cuda.is_available() else 'CPU only')"
```

If CUDA is unavailable, CPU inference remains possible for the first tiny-network lesson.

## 3. Install learning dependencies

```powershell
pip install transformers accelerate pillow safetensors
```

The VLM model's card may specify additional compatible dependencies. Install those only when needed.

## 4. Verify Android tools

In Android Studio, open SDK Manager and install Android SDK Platform-Tools. Add the platform-tools directory to PATH or use Android Studio's terminal.

```powershell
adb version
adb devices
```

Enable Developer options and USB debugging on the phone. See [device check](../docs/ANDROID_DEVICE_CHECK.md).

## 5. First diagnostic

Run:

```powershell
python -c "import torch; import transformers; from PIL import Image; print('torch', torch.__version__); print('transformers', transformers.__version__); print('CUDA', torch.cuda.is_available())"
```

Keep the output in your notes. If any import fails, fix the environment before continuing.
