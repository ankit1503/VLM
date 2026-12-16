# Lesson 2 — Image preprocessing

## Why preprocessing matters

A model does not directly understand a JPEG file. The image must be decoded into pixels and transformed into the size, channel order, numeric range and normalization expected by the pretrained model.

A mismatch can silently reduce model quality even when the code runs.

## Concepts

- **Decode:** turn a JPEG/PNG file into a pixel array.
- **Color channels:** RGB means red, green, blue. Some libraries also use BGR.
- **Resize/crop:** make image dimensions match the model's input policy.
- **Tensor layout:** PyTorch vision models commonly use `[batch, channels, height, width]`.
- **Normalization:** transform pixel values using the model's documented mean and standard deviation.

For a channel value (x) in the range [0, 1], common normalization is:

`x_normalized = (x - mean) / std`

Never invent the mean/std values. Use the exact processor bundled with the selected checkpoint for real model inference.

## Run

```powershell
pip install pillow
python lessons/lesson-02-image-preprocessing/image_to_tensor.py path\to\photo.jpg
```

The script demonstrates a generic RGB tensor conversion. It deliberately does not claim to reproduce SmolVLM's full processor. The actual VLM processor is used in Lesson 8.
