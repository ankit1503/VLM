# Lesson 8 — Run SmolVLM end-to-end on a local image

Model: [HuggingFaceTB/SmolVLM-500M-Instruct](https://huggingface.co/HuggingFaceTB/SmolVLM-500M-Instruct).

Read the current model card first. Model APIs and required dependency versions can change.

## Install

Install PyTorch using the official selector (https://pytorch.org/get-started/locally/), then:

```powershell
pip install transformers accelerate pillow safetensors
```

## Prepare an image

Place a photo you are allowed to use at `assets/sample-images/test.jpg`. Do not put private or sensitive photos in this public repository.

## Run

```powershell
python lessons/lesson-08-smolvlm-end-to-end/run_smolvlm.py assets/sample-images/test.jpg --question "Describe the main objects in this image."
```

This baseline uses the model's processor and generation API. Earlier lessons explain what happens inside the `generate()` abstraction.

## Experiments
Ask at least three questions about one image: what objects are visible, what is a clearly visible person holding, and describe the scene. Try another image with multiple objects. Record uncertainty and mistakes.

## Troubleshooting
- CUDA out of memory: close other GPU applications or use CPU for a correctness test.
- Model/API error: follow the current model card and compatible Transformers release.
- Download error: check network access and model availability.
- Weak answer: inspect image quality, prompt and preprocessing before changing decoding.
