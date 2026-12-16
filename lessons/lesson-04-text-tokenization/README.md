# Lesson 4 — Text tokenization and embeddings

## Tokenization

A tokenizer converts text into a sequence of integer IDs from a vocabulary. A token may be a word, subword, punctuation mark or special control token.

For example, a sentence is not guaranteed to map to one ID per word. Inspect the actual tokenizer instead of guessing.

## Common model inputs

- `input_ids`: token IDs.
- `attention_mask`: usually marks real tokens versus padding.
- Special tokens: mark message boundaries, roles, image locations or task control.
- Token embeddings: learned vectors looked up using token IDs.

## Practical task

Use the processor/tokenizer associated with the selected VLM checkpoint. Print:
1. The original question.
2. Token IDs.
3. Decoded token sequence.
4. Attention mask shape.
5. Embedding shape where accessible.

Do not feed a generic tokenizer's output into a model trained with a different tokenizer.
