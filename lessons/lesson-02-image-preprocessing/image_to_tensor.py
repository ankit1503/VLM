"""Generic RGB image-to-tensor demo; not model-specific VLM preprocessing."""
import argparse
from pathlib import Path
from PIL import Image
import torch
from torchvision.transforms import ToTensor


def main() -> None:
    parser = argparse.ArgumentParser()
    parser.add_argument("image", type=Path)
    args = parser.parse_args()
    if not args.image.is_file():
        raise FileNotFoundError(args.image)

    with Image.open(args.image) as opened:
        rgb = opened.convert("RGB")
        tensor = ToTensor()(rgb)  # [C,H,W], float32, values [0,1]

    batch = tensor.unsqueeze(0)  # [B,C,H,W]
    print("Image size (W,H):", rgb.size if "rgb" in locals() else "see source")
    print("Tensor [C,H,W]:", tuple(tensor.shape))
    print("Batch [B,C,H,W]:", tuple(batch.shape))
    print("dtype:", batch.dtype)
    print("min/max:", float(batch.min()), float(batch.max()))


if __name__ == "__main__":
    main()
