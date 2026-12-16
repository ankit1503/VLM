# Lesson 6 — Transformer inference, attention and KV cache

## Self-attention
Given hidden states X, the transformer computes:

`Q = XWq`
`K = XWk`
`V = XWv`

Scaled dot-product attention:

`Attention(Q,K,V) = softmax(QKᵀ / sqrt(dk)) V`

- Query: what a position is looking for.
- Key: what each position offers for matching.
- Value: information mixed according to attention weights.
- dk: key dimension used for scaling.

Real implementations also use masks, multiple heads, positional encodings and sometimes grouped-query attention.

## Prefill and decode
Prefill processes the input sequence and computes attention state. Decode generates tokens sequentially. KV cache stores prior keys/values so earlier token projections need not be recomputed for every next token.

## Performance implications
- Prefill is affected by input sequence length and visual context length.
- Decode is affected by model compute, memory bandwidth, cache size and output length.
- Images can contribute many visual positions and make prefill expensive.

## Exercises
1. Explain Q, K, V shapes for batch, head and sequence dimensions.
2. Why scale by `sqrt(dk)`?
3. What work does a KV cache avoid?
4. Why can a longer visual context increase memory and prefill cost?
