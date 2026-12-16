"""Run SmolVLM-500M-Instruct for image question answering.

Example:
python lessons/lesson-08-smolvlm-end-to-end/run_smolvlm.py photo.jpg --question "What is in this picture?"

Check the model card for current version requirements and usage updates.
"""
import argparse
from pathlib import Path
import torch
from PIL import Image
from transformers import AutoProcessor, AutoModelForVision2Seq

MODEL_ID = "HuggingFaceTB/SmolVLM-500M-Instruct"


def main() -> None:
    parser = argparse.ArgumentParser()
    parser.add_argument("image", type=Path)
    parser.add_argument("--question", default="Describe this image.")
    parser.add_argument("--max-new-tokens", type=int, default=100)
    args = parser.parse_args()

    if not args.image.is_file():
        raise FileNotFoundError(f"Image does not exist: {args.image}")
    if args.max_new_tokens <= 0:
        raise ValueError("--max-new-tokens must be positive")

    device = "cuda" if torch.cuda.is_available() else "cpu"
    dtype = torch.float16 if device == "cuda" else torch.float32
    print(f"Device: {device}; dtype: {dtype}")

    processor = AutoProcessor.from_pretrained(MODEL_ID)
    model = AutoModelForVision2Seq.from_pretrained(
        MODEL_ID,
        torch_dtype=dtype,
    ).to(device)
    model.eval()

    with Image.open(args.image) as opened:
        image = opened.convert("RGB")

    messages = [{
        "role": "user",
        "content": [
            {"type": "image"},
            {"type": "text", "text": args.question},
        ],
    }]
    prompt = processor.apply_chat_template(
        messages,
        add_generation_prompt=True,
    )
    inputs = processor(
        text=prompt,
        images=[image],
        return_tensors="pt",
    )
    inputs = {
        key: value.to(device) if isinstance(value, torch.Tensor) else value
        for key, value in inputs.items()
    }

    print("\nInput tensors:")
    for key, value in inputs.items():
        if isinstance(value, torch.Tensor):
            print(f"  {key}: shape={tuple(value.shape)}, dtype={value.dtype}")

    with torch.inference_mode():
        output_ids = model.generate(
            **inputs,
            max_new_tokens=args.max_new_tokens,
            do_sample=False,
        )

    answer = processor.batch_decode(
        output_ids,
        skip_special_tokens=True,
    )
    print("\nGenerated response:")
    print(answer[0])


if __name__ == "__main__":
    main()
