# VLM inference flow

A typical image-question-answering VLM performs the following conceptual steps. Exact internal implementation varies by architecture.

```mermaid
flowchart TD
    A[Image file] --> B[Decode RGB pixels]
    B --> C[Resize and normalize]
    C --> D[Vision encoder]
    D --> E[Visual feature tensors]
    E --> F[Multimodal adapter / projection]
    G[User question] --> H[Chat template and tokenizer]
    H --> I[Text token embeddings]
    F --> J[Combine visual and text context]
    I --> J
    J --> K[Language transformer prefill]
    K --> L[Next-token logits]
    L --> M[Decoding strategy]
    M --> N{End token?}
    N -- No --> O[Append token and decode next step]
    O --> L
    N -- Yes --> P[Detokenize answer]
```

## Shapes are model-specific

Never assume one universal vision-token shape. It depends on image dimensions, patching/cropping policy, encoder architecture, batching and model implementation. Inspect the actual processor output and intermediate tensors.

## Two important phases

- **Prefill:** process the prompt and visual context. This often has a large one-time compute and memory cost.
- **Decode:** generate answer tokens sequentially. A KV cache can reuse attention state from earlier tokens.

## Correctness before optimization

First verify a known image/question pair. Then measure preprocessing, prefill, decode and total time separately if the runtime exposes those timings. Only optimize after the baseline is reproducible.
