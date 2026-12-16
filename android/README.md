# Android deployment

This directory will hold the Android Studio app and native inference integration after the PC lessons are complete.

## Planned user flow
1. Select a photo using Android Photo Picker.
2. Enter a question.
3. Prepare image exactly as selected model/runtime expects.
4. Pass image and question to local inference runtime.
5. Display generated response.

## Sequence
1. Identify Snapdragon/Exynos variant.
2. Build and run a documented llama.cpp Android example with a compatible SmolVLM GGUF.
3. Validate image input and text generation in airplane mode.
4. Add Kotlin UI and model loading.
5. Add JNI bridge only if required.
6. Measure latency, memory and thermal behaviour.

Do not commit model binaries or personal images. Record model source, revision, license, quantization and runtime version before shipping.
