# Lesson 3 — Vision encoder

The vision encoder turns pixels into visual features. It generally does not output a sentence; it outputs tensors that represent image content.

## Concepts
- Patch-based encoders split an image into regions.
- Patch embedding maps each region into a feature vector.
- Positional information represents where a patch came from.
- Transformer blocks update patch representations through attention and feed-forward layers.
- The result is a sequence/collection of visual features.

## Practical inspection
With the actual checkpoint in Lesson 8, inspect:
1. Processor pixel tensor keys and shapes.
2. Vision encoder configuration.
3. Vision feature output shape.
4. Image dimensions and crop/patch count if exposed.

Never assume one universal patch count or embedding width. They depend on architecture and preprocessing.

## Exercise
Why might a model preserve hundreds of visual feature vectors rather than compressing the whole image into one class label? How could that help answer questions about multiple objects and relationships?
