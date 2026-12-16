# Lesson 9 — Profiling and optimization

Measure before optimizing. Record:
- Model load time separately from inference time.
- Image preprocessing time.
- Prefill/first-token latency if available.
- Decode time and generated tokens/second.
- Total request time.
- Peak host/GPU memory where measurable.
- Phone temperature and sustained performance.

## Precision and quantization
- FP32: 32-bit floating point baseline.
- FP16/BF16: lower-precision floating formats supported by some hardware/operators.
- INT8/INT4: lower-bit quantized representations; schemes differ.

Quantization reduces weight storage but does not guarantee proportional speedup. Kernels, activations, KV cache, vision path and memory bandwidth also matter.

## Repeatable protocol
1. Fix the same image and question.
2. Fix output token limit and decoding settings.
3. Run one warm-up.
4. Run multiple measured repetitions.
5. Report median and range.
6. Check answer quality after each optimization.
