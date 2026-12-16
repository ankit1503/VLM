# VLM inference glossary

| Term | Meaning |
|---|---|
| Tensor | A multi-dimensional array of numbers processed by the model. |
| Shape | The dimensions of a tensor, for example `[1, 4]`. |
| Parameter | A learned number in a model, commonly a weight or bias. |
| Weight | A learned value that scales or mixes input features. |
| Bias | A learned offset added by a layer. |
| Forward pass | The sequence of calculations from input to model output. |
| Inference | Using a trained model to produce outputs without updating its parameters. |
| Training | Updating model parameters using a loss and an optimizer. |
| Evaluation mode | Model mode selected with `model.eval()`; affects layers such as Dropout and BatchNorm. |
| Inference mode | PyTorch context that disables autograd bookkeeping for inference. |
| Preprocessing | Transforming raw user input into the exact format expected by the model. |
| Tokenizer | Converts text into token IDs and related model inputs. |
| Embedding | A learned vector representation of a token or other input. |
| Vision encoder | Neural network that extracts features from an image. |
| Projection | Maps visual features into the feature space expected by the language component. |
| Logits | Raw, unnormalized scores for possible next tokens. |
| Softmax | Converts a vector of logits into probabilities that sum to one. |
| Decoding | Chooses a token from model scores. |
| Prefill | Processes the input prompt/context and builds attention state. |
| Decode step | Generates a subsequent token using previously computed state. |
| KV cache | Stores attention keys and values so prior context need not be recomputed at every generation step. |
| Quantization | Represents weights/activations with lower precision or fewer bits to reduce storage or compute cost. |
| Latency | Time taken for an operation or response. |
| Throughput | Amount of work completed per unit time, often tokens per second. |
| ONNX | An open model-interchange format; conversion is architecture and operator dependent. |
| GGUF | A model file format used by llama.cpp and related tooling. |
| ExecuTorch | PyTorch's edge inference runtime and export ecosystem. |
