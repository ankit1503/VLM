# Lesson 5 — Multimodal fusion

## Why fusion is needed

The vision encoder and language model may use different feature dimensions and were trained for different tasks. A multimodal model needs a mechanism to make visual information usable by the language model.

A common design:
1. Vision encoder extracts a sequence of visual feature vectors.
2. A projection/adapter maps feature dimensions into the language model's representation space.
3. The model inserts or otherwise conditions on those visual features alongside text tokens.
4. The language model processes the combined context.

Exact fusion strategy is architecture-specific. Do not assume every VLM literally concatenates image tokens and text tokens in the same way.

## Example dimension reasoning

If visual features have shape `[B, N, Dv]` and a projection maps from `Dv` to language width `Dl`, the projected features have shape `[B, N, Dl]`.

Here:
- B = batch size
- N = number of visual feature positions
- Dv = vision feature width
- Dl = language model hidden width

The values must be read from the checkpoint/configuration and runtime tensors.

## Exercise

Why is a learned projection useful when vision and language feature widths are different? What information could be lost if all image features were compressed into a single vector?
