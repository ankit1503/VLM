# VLM inference flow

A typical image-question-answering model follows these conceptual steps. Exact fusion varies by architecture.

```mermaid
flowchart TD
 A[Image] --> B[Decode RGB]
 B --> C[Resize and normalize]
 C --> D[Vision encoder]
 D --> E[Visual features]
 E --> F[Projection or adapter]
 G[Question] --> H[Chat template and tokenizer]
 H --> I[Text embeddings]
 F --> J[Combine/condition image and text]
 I --> J
 J --> K[Transformer prefill]
 K --> L[Next-token logits]
 L --> M[Decoding]
 M --> N{End token?}
 N -- No --> O[Append token and decode]
 O --> L
 N -- Yes --> P[Detokenize answer]
```

## Tensor shape discipline
Never assume a universal image-token count or hidden dimension. Resolution, crops, patch policy, batch size and architecture matter. Print actual tensors and inspect model configuration.

## Prefill and decode
- Prefill processes input text and visual context, often a substantial one-time cost.
- Decode generates tokens sequentially. KV cache reuses attention keys/values.

Validate a fixed image/question pair, then measure preprocessing, prefill, decode and total response time where exposed by the runtime.
