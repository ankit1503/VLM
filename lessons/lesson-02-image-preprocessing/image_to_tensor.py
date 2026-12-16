"""Convert an image to a generic RGB float tensor for inspection.

This is a teaching example, not the SmolVLM model-specific preprocessing pipeline.
"""
import argparse
from pathlib import Path
import torch
from PIL import Image
from torchvision.transforms import ToTensor


def main() -> None:
    parser = argparse.ArgumentParser()
    parser.add_argument("image", type=Path)
    args = parser.parse_args()
    if not args.image.is_file():
        raise FileNotFoundError(f"Image does not exist: {args.image}")

    with Image.open(args.image) as image:
        rgb = image.convert("RGB")
        tensor = ToTensor()(rgb)  # [C, H, W], float32, values in [0, 1]

    batched = tensor.unsqueeze(0)  # [1, C, H, W]
    print("Original image size (W,H):", Image.open(args.image).size)
    print("Tensor shape [C,H,W]:", tuple(tensor.shape))
    print("Batched shape [B,C,H,W]:", tuple(batched.shape))
    print("dtype:", batched.dtype)
    print("min/max:", float(batched.min()), float(batched.max()))


if __name__ == "__main__":
    main()
