# Lesson 9 — Profiling and optimization

## Measure before optimizing

Record:
- Model download and load time (report separately).
- Image preprocessing time.
- Prefill/first-token latency if the runtime exposes it.
- Decode time and generated tokens/second.
- Total request time.
- Peak host/GPU memory where measurable.
- Device temperature and sustained behaviour on Android.

## Precision

- FP32: 32-bit floating point, commonly a baseline.
- FP16/BF16: lower-precision floating formats supported by some hardware/operators.
- INT8/INT4: lower-bit quantized representations; actual schemes differ.

Quantization reduces weight storage, but it does not guarantee a proportional speedup. Runtime kernels, activations, KV cache, vision path and memory bandwidth matter.

## Experiment protocol

1. Fix the same image and question.
2. Fix output token limit and decoding configuration.
3. Run one warm-up.
4. Run several measured repetitions.
5. Report median and range, not one lucky measurement.
6. Verify answer quality after each optimization.
