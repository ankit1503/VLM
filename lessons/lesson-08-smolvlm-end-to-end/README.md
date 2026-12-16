# Lesson 8 — Run SmolVLM end-to-end on a local image

## Model

[HuggingFaceTB/SmolVLM-500M-Instruct](https://huggingface.co/HuggingFaceTB/SmolVLM-500M-Instruct)

Read the model card first. Follow its current recommended Transformers version and usage example. Model implementations and APIs can change.

## Install

From an activated environment, install PyTorch from the official selector, then:

```powershell
pip install transformers accelerate pillow safetensors
```

## Prepare a test image

Place a photo you are allowed to use at `assets/sample-images/test.jpg`. Avoid private or sensitive photos in this public learning repository.

## Run

```powershell
python lessons/lesson-08-smolvlm-end-to-end/run_smolvlm.py assets/sample-images/test.jpg --question "Describe the main objects in this image."
```

The script uses the official processor and model generation API as a baseline. Later lessons inspect the steps that `generate()` encapsulates.

## Experiments

Ask at least three questions about one image:
- What objects are visible?
- What is the person holding? (Only if a person and object are clearly visible.)
- Describe the scene.

Try another image with multiple objects. Record cases where the model is uncertain or misses spatial relationships.

## Troubleshooting

- CUDA out of memory: try CPU, close other GPU applications, or reduce model input resolution only through a documented processor setting.
- Unsupported model class/API: check the current model card and Transformers version; do not randomly change model classes.
- Download error: verify network access and Hugging Face access to the model.
- Low-quality answer: inspect the input image, prompt, preprocessing and model limitations before changing decoding settings.
