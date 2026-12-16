# Lesson 2 — Image preprocessing

## Why it matters
A model does not directly understand a JPEG file. Decode it into pixels, then transform it to the expected image size, channel order, numeric range and normalization. A mismatch may execute without errors but reduce accuracy.

## Concepts
- Decode: JPEG/PNG becomes a pixel array.
- Color channels: RGB is red, green, blue. Some libraries use BGR.
- Resize/crop: match model input policy.
- Tensor layout: PyTorch vision models commonly use `[batch, channels, height, width]`.
- Normalization: use the model's documented channel mean and standard deviation.

For channel value x in [0,1]: `x_normalized = (x - mean) / std`.

Never invent mean/std values. Use the exact processor provided with the checkpoint for real VLM inference.

## Run
Install torchvision if required by your PyTorch environment:

```powershell
python lessons/lesson-02-image-preprocessing/image_to_tensor.py path\to\photo.jpg
```

This generic demo does not reproduce SmolVLM's full image processor. Lesson 8 uses the checkpoint-specific processor.
