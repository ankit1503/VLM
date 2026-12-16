# Lesson 7 — Logits and text decoding

## Logits

The language model produces a vector of raw scores for the next token. These scores are called logits. They are not probabilities and may be negative or positive.

## Softmax

For logits z, softmax converts scores into normalized probabilities:

`p(i) = exp(z(i)) / sum_j exp(z(j))`

The probabilities sum to 1 (up to numerical precision).

## Decoding methods

- Greedy: choose the highest-probability token each step.
- Temperature: adjust the sharpness of the distribution before sampling.
- Top-k: sample only among the k highest-scoring tokens.
- Top-p: sample from the smallest set whose cumulative probability reaches p.

Greedy decoding is deterministic for a fixed model/input and runtime (subject to numerical differences). Sampling introduces variability.

## Exercise

For logits `[2.0, 1.0, 0.1]`, calculate which index greedy decoding selects. Then use PyTorch softmax to inspect the probability distribution.
