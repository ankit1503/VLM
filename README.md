# MiniVLM — Learn Vision-Language Model Inference and Android Deployment

A practical, step-by-step course for understanding VLM inference and running a compact vision-language model locally on a Samsung Galaxy S22 Ultra (12 GB RAM).

> **Learning principle:** understand every stage and tensor before hiding it behind `model.generate()`. We begin with a tiny neural network, then inspect a real VLM, then deploy a compatible quantized model to Android.

## Target outcome

Select a photo on an Android phone, ask a natural-language question about it, and receive an answer generated locally without sending the image to a cloud API.

## Target hardware and development environment

- Phone: Samsung Galaxy S22 Ultra, 12 GB RAM. The chipset variant is not yet known (Snapdragon 8 Gen 1 or Exynos 2200 depending on region).
- PC: Windows, 16 GB RAM, NVIDIA GPU; Android Studio installed.
- Model for learning: [HuggingFaceTB/SmolVLM-500M-Instruct](https://huggingface.co/HuggingFaceTB/SmolVLM-500M-Instruct).
- Python learning stack: PyTorch, Transformers, Pillow.
- Android deployment candidate: llama.cpp with a supported SmolVLM GGUF model. Runtime, quantization, and backend compatibility must be verified against the exact device variant and model artifact.

## Course map

| Lesson | Topic | Deliverable |
|---|---|---|
| 0 | Environment and project setup | Working Python environment and ADB connection |
| 1 | Neural-network inference fundamentals | Tiny PyTorch model, tensor-shape tracing |
| 2 | Image preprocessing | RGB image converted into a correctly normalized tensor |
| 3 | Vision encoder | Inspect visual feature tensors and patch representations |
| 4 | Text processing | Tokenizer, token IDs, attention masks and embeddings |
| 5 | Multimodal fusion | Understand how image features enter the language model |
| 6 | Transformer inference | Q/K/V, attention, logits, prefill and KV cache |
| 7 | Text generation | Greedy decoding, sampling, temperature, top-k and top-p |
| 8 | Real VLM end-to-end | Ask questions about local images using SmolVLM |
| 9 | Profiling and optimization | Measure latency, memory, precision and quantization |
| 10 | Export formats | Understand PyTorch checkpoints, ONNX, GGUF and ExecuTorch |
| 11 | Android runtime | Build a local inference bridge using a compatible runtime |
| 12 | Android app | Gallery picker, image/question UI and local answer |
| 13 | Device validation | Offline tests, performance measurements and limitations |

## Repository layout

```text
VLM/
├── README.md
├── docs/
│   ├── ROADMAP.md
│   ├── GLOSSARY.md
│   ├── ANDROID_DEVICE_CHECK.md
│   └── INFERENCE_FLOW.md
├── setup/
│   ├── windows.md
│   └── requirements-learning.txt
├── lessons/
│   ├── lesson-01-inference-fundamentals/
│   ├── lesson-02-image-preprocessing/
│   ├── lesson-03-vision-encoder/
│   ├── lesson-04-text-tokenization/
│   ├── lesson-05-multimodal-fusion/
│   ├── lesson-06-transformer-inference/
│   ├── lesson-07-decoding/
│   ├── lesson-08-smolvlm-end-to-end/
│   ├── lesson-09-profiling-optimization/
│   └── lesson-10-export-deployment/
├── android/
│   └── README.md
└── assets/
    └── sample-images/
```

## Start here

1. Read [the roadmap](docs/ROADMAP.md).
2. Follow [Windows setup](setup/windows.md).
3. Complete [Lesson 1](lessons/lesson-01-inference-fundamentals/README.md).
4. Do not move to the next lesson until you can explain the tensor dimensions and run the code.

## Important notes

- This repository teaches inference, not training a VLM from scratch.
- A `.pth` checkpoint is not automatically an ONNX, GGUF, or mobile-runtime model. Conversion depends on architecture and export support.
- ONNX is an optional interoperability route; it is not required for the llama.cpp/GGUF path.
- Do not commit pretrained model weights, private photos, API keys, or large binary artifacts. Download model assets using the official model instructions.
- A successful PC inference test does not prove the same model or runtime will work on Android. Device memory, operator support, quantization, and chipset/backend support must be tested independently.
- This project is educational. Model outputs can be wrong; do not treat them as authoritative descriptions of people or sensitive situations.

## Official references

- [SmolVLM-500M-Instruct model card](https://huggingface.co/HuggingFaceTB/SmolVLM-500M-Instruct)
- [PyTorch](https://pytorch.org/)
- [Transformers documentation](https://huggingface.co/docs/transformers)
- [llama.cpp](https://github.com/ggml-org/llama.cpp)
- [Android Studio](https://developer.android.com/studio)
- [Android Debug Bridge](https://developer.android.com/tools/adb)
