# Lesson 6 — Transformer inference, attention and KV cache

## Self-attention

For hidden states X, a transformer computes query, key and value projections:

`Q = XWq`
`K = XWk`
`V = XWv`

Scaled dot-product attention:

`Attention(Q,K,V) = softmax(QKᵀ / sqrt(dk)) V`

- Query: what a position is looking for.
- Key: what each position offers for matching.
- Value: information mixed according to attention weights.
- dk: key dimension used for scaling.

The real implementation includes attention masks, multiple heads, tensor reshaping, rotary/other position handling and sometimes grouped-query attention.

## Prefill and decode

**Prefill** processes the input sequence and computes attention states for the prompt/context. **Decode** generates one or more new tokens sequentially. The KV cache stores previous keys and values so each new token does not need to recompute all previous token projections.

## Performance implications

- Prefill time is influenced by input sequence length and visual context.
- Decode time is influenced by model compute, memory bandwidth, cache size and generated-token count.
- Images can contribute many visual tokens and make prefill expensive.

## Exercises

1. Explain the shapes of Q, K and V for a batch, head and sequence.
2. Why divide scores by `sqrt(dk)`?
3. What work does a KV cache avoid?
4. Why does a longer image/context often increase prefill memory and compute?
