# VLM inference glossary

| Term | Meaning |
|---|---|
| Tensor | Multi-dimensional array processed by the model. |
| Shape | Tensor dimensions, e.g. `[1,4]`. |
| Parameter | Learned model value such as a weight or bias. |
| Forward pass | Calculations from inputs to model outputs. |
| Inference | Use learned parameters to produce outputs without updating them. |
| Training | Update parameters using loss, gradients and an optimizer. |
| Evaluation mode | `model.eval()`; changes Dropout and BatchNorm behaviour. |
| Inference mode | PyTorch context that disables autograd bookkeeping. |
| Preprocessing | Convert raw inputs to model's expected format. |
| Tokenizer | Converts text to token IDs. |
| Embedding | Learned vector representation of a token or feature. |
| Vision encoder | Extracts representations from image pixels. |
| Projection | Maps visual features into language-model feature space. |
| Logits | Raw unnormalized scores for next-token candidates. |
| Softmax | Converts scores to probabilities summing to one. |
| Decoding | Chooses next token from scores/probabilities. |
| Prefill | Processes prompt/context and establishes attention state. |
| Decode step | Generates subsequent tokens sequentially. |
| KV cache | Stores attention keys/values to avoid recomputation. |
| Quantization | Uses lower precision/fewer bits to reduce size or compute. |
| Latency | Time taken for an operation or response. |
| Throughput | Work per unit time, often tokens/second. |
| ONNX | Interoperable computation graph format; runtime support varies. |
| GGUF | Model container used by llama.cpp ecosystem. |
| ExecuTorch | PyTorch edge inference/export ecosystem. |
