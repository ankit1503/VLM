# MiniVLM course roadmap

## Project goal

Build a real image-question-answering application whose inference runs locally on a Samsung Galaxy S22 Ultra. The course is deliberately staged: first learn numerical inference in a tiny network, then inspect each VLM subsystem, and only then deploy.

## Milestones and exit criteria

### Milestone A — Understand inference
- Explain parameters, tensors, layers, forward pass, evaluation mode and inference mode.
- Run the tiny model in Lesson 1.
- Calculate and verify layer parameter counts and output shapes.

### Milestone B — Understand multimodal input
- Convert an image into a tensor.
- Explain pixel layout, resizing and normalization.
- Tokenize a question and inspect IDs and masks.
- Trace image features and text features through the model.

### Milestone C — Understand generation
- Explain why a language model produces logits over a vocabulary.
- Calculate softmax probabilities.
- Implement greedy next-token selection.
- Understand prefill, decode and KV cache.

### Milestone D — Run the reference VLM on PC
- Load SmolVLM with the model's documented Transformers interface.
- Run at least three local image/question examples.
- Record model load time, first-token latency, total generation time and peak memory where available.

### Milestone E — Deploy to Android
- Identify the phone chipset and Android version.
- Choose a model artifact/runtime combination documented to support the architecture.
- Build a minimal Android application that loads a local model.
- Verify airplane-mode inference with test images.
- Measure latency, memory and thermal behaviour.

## Model choice

Start learning with **SmolVLM-500M-Instruct**. A 500M-parameter model is a reasonable educational starting point and is much more compact than multi-billion-parameter VLMs. Parameter count alone does not determine runtime memory: vision resolution, intermediate activations, KV cache, runtime overhead and weight precision also matter.

Treat GGUF + llama.cpp as the initial Android deployment candidate because the project has a practical Android build path. Before downloading a quantized artifact, verify:
1. It is explicitly compatible with the selected SmolVLM architecture.
2. The model repository documents the exact file and conversion/quantization provenance.
3. The installed llama.cpp version supports the required architecture and multimodal image path.
4. The artifact license permits the intended use.

ExecuTorch is an alternative to evaluate later. Do not try to force an unsupported model into a runtime merely because the runtime supports Android.

## Hardware uncertainty

The S22 Ultra is sold with Snapdragon 8 Gen 1 or Exynos 2200 variants in different markets. Do not assume which one the device has. See [device check](ANDROID_DEVICE_CHECK.md). CPU inference is the initial correctness baseline; accelerator use comes only after a compatible backend and operator coverage are established.
