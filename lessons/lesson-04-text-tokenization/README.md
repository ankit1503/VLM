# Lesson 4 — Text tokenization and embeddings

A tokenizer converts text into integer IDs from a vocabulary. A token can be a word, subword, punctuation or special control token. Do not assume one ID per word.

## Common inputs
- `input_ids`: token IDs.
- `attention_mask`: often identifies real tokens versus padding.
- Special tokens: delimit roles/messages or indicate image/task positions.
- Token embeddings: learned vectors looked up from token IDs.

Use the tokenizer/processor belonging to the checkpoint. Do not pass one model's token IDs into a different model's tokenizer.

## Practical task
For a prompt, print the original string, token IDs, decoded tokens, attention-mask shape and embedding shape where accessible. Explain what each dimension represents.
