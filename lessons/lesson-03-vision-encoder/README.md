# Lesson 3 — Vision encoder

## Purpose

The vision encoder turns pixels into visual features that a language model can use. It does not normally output a sentence. It outputs tensors representing information extracted from image regions.

## Concepts to learn

- Patch-based image encoders split an image into smaller regions.
- A patch embedding maps each region into a feature vector.
- Position information tells the model where a patch came from.
- Transformer blocks update patch representations using attention and feed-forward layers.
- The output is a sequence or collection of visual features; exact dimensions depend on the selected architecture and processor.

## Practical inspection

In Lesson 8, use the model's public Transformers components and processor to inspect actual input and output tensor shapes. Do not assume a universal patch count or embedding width. Record:
- Processor output image tensor key and shape.
- Vision encoder configuration.
- Vision feature output shape.
- Image size and number of image crops/patches, if exposed.

## Exercise

Explain why a vision encoder can output hundreds of feature vectors instead of a single class label. Relate this to answering questions about multiple objects and their spatial relationships.
