# Course roadmap

Goal: build local image-question-answering on a Samsung Galaxy S22 Ultra (12 GB RAM). Learn inference internals before Android integration.

## Milestones
1. Fundamentals: tensor shapes, weights, forward pass, eval/inference mode.
2. Image path: decode, RGB, resize, normalize, tensor layout.
3. Vision encoder: patch features and image embeddings.
4. Text path: tokenizer, IDs, attention masks and embeddings.
5. Multimodal fusion: projection/adapter and image-text conditioning.
6. Transformer inference: Q/K/V, attention, logits, prefill and KV cache.
7. Decoding: greedy, temperature, top-k and top-p.
8. Run SmolVLM-500M-Instruct locally on PC.
9. Profile latency/memory and explore quantization.
10. Export and deploy with a runtime supporting the architecture.
11. Build Android UI and verify offline inference.

## Selected model
[SmolVLM-500M-Instruct](https://huggingface.co/HuggingFaceTB/SmolVLM-500M-Instruct) is a compact learning model. Parameter count is not total runtime memory: image resolution, activations, KV cache, precision and runtime overhead matter.

## Deployment
First run official Transformers inference on PC. For Android, evaluate a supported SmolVLM GGUF + llama.cpp route. Verify architecture support, artifact source, revision, quantization and license. ONNX is optional, not a mandatory intermediate. ExecuTorch is an alternative only if the architecture/export path is supported.

## Hardware
S22 Ultra variants use Snapdragon 8 Gen 1 or Exynos 2200 depending on market. Exact variant is not yet confirmed. Begin with CPU correctness and verify backend/operator support before accelerator work.
