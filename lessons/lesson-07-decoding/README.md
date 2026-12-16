# Lesson 7 — Logits and text decoding

## Logits
The language model outputs raw scores for candidate next tokens. These scores are logits, not probabilities.

## Softmax
For logits z:

`p(i) = exp(z(i)) / sum_j exp(z(j))`

The resulting probabilities sum to one (subject to numeric precision).

## Decoding strategies
- Greedy: choose the highest-probability token.
- Temperature: adjust distribution sharpness before sampling.
- Top-k: sample among only the k highest-scoring tokens.
- Top-p: sample from the smallest set reaching cumulative probability p.

Greedy is deterministic for fixed inputs/model/runtime, apart from possible numerical differences. Sampling introduces variability.

## Exercise
For logits `[2.0,1.0,0.1]`, determine the greedy index. Then use `torch.softmax` to inspect the probabilities.
