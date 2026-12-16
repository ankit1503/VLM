# Lesson 5 — Multimodal fusion

The vision encoder and language model can use different feature widths and were trained for different purposes. A VLM connects the two so visual content can condition language generation.

A common pattern:
1. Vision encoder extracts visual features.
2. Projection/adapter maps visual features into the language model's representation space.
3. Model uses projected image information with the text context.
4. Language model generates a response conditioned on both modalities.

Fusion is architecture-specific; do not assume every VLM literally concatenates image and text tokens in the same way.

## Dimension example
If visual features have shape `[B,N,Dv]` and a projection maps width `Dv` to `Dl`, projected shape is `[B,N,Dl]`.

- B: batch size
- N: number of visual positions
- Dv: vision feature width
- Dl: language hidden width

Read actual values from model config and runtime tensors.

## Exercise
Why is a learned projection useful when visual and language feature widths differ? What detail might be lost by compressing an entire image into one vector?
