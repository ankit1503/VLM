# Lesson 10 — Model formats and deployment

| Format | Meaning | Typical purpose |
|---|---|---|
| PyTorch checkpoint (.pt/.pth/safetensors) | Parameters and sometimes training state | Load into matching architecture |
| ONNX (.onnx) | Interoperable computation graph | Cross-runtime deployment if operators are supported |
| GGUF (.gguf) | Model container used by llama.cpp ecosystem | Local inference with supported backends |
| ExecuTorch (.pte) | Exported program for ExecuTorch | Edge inference with supported operators/delegates |

A file extension does not make a model compatible. Architecture, weights, preprocessing, tokenizer, operators and runtime must match.

## Important
PyTorch → ONNX → GGUF is not a universal pipeline. Evaluate separate routes:
1. Model artifacts explicitly supported by llama.cpp (GGUF path).
2. Architecture/export support in ExecuTorch (PTE path).

Do not convert through ONNX unless a concrete backend/tool requires it.

## Android sequence
1. Build a documented llama.cpp Android example with a compatible SmolVLM GGUF artifact.
2. Keep model assets outside the APK initially.
3. Verify image input and text generation on device in airplane mode.
4. Add Kotlin UI and model loading.
5. Add JNI bridge if needed by the native runtime integration.
6. Measure latency, memory and thermal behaviour.

Record model source, exact revision, license, quantization and runtime version. Do not commit large model binaries.
