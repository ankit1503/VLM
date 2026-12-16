# Lesson 1 — Neural-network inference fundamentals

## Learning objectives
By the end, you can explain training vs inference, tensors and shapes, weights/biases, a forward pass, evaluation mode and inference mode. You will run a tiny model and trace each tensor.

## 1. What is inference?
A trained network stores learned parameters. Inference uses them to calculate outputs for new input data. Ordinary inference does not update parameters.

Training typically has four stages:
1. Forward pass: calculate a prediction.
2. Loss: compare it with the target.
3. Backpropagation: calculate gradients.
4. Optimizer step: update parameters.

Inference normally uses a forward pass plus post-processing. No loss-driven weight update is performed.

## 2. What is a tensor?
A tensor is a multi-dimensional array of numbers:
- Scalar: shape `[]`
- Vector: shape `[4]`
- Matrix: shape `[2,4]`
- Batch of vectors: shape `[batch_size, features]`

Our input has one sample and four features, therefore shape `[1,4]`.

## 3. Linear layer mathematics
A fully connected layer computes:

`Y = XW + b`

For input `X` shape `[1,4]`, a `Linear(4,8)` layer has weight shape `[4,8]` and bias shape `[8]`. Output shape is `[1,8]`.

Parameter count: `4 × 8 + 8 = 40`.

In general, `Linear(in_features, out_features)` has `in_features × out_features + out_features` parameters.

## 4. ReLU
ReLU is elementwise: `ReLU(x) = max(0,x)`. Example: `[-2,3,-1,5]` becomes `[0,3,0,5]`.

## 5. Run the model
From the repository root:

```powershell
python lessons/lesson-01-inference-fundamentals/simple_inference.py
python lessons/lesson-01-inference-fundamentals/inspect_parameters.py
```

Expected shapes:
```text
Input:        [1, 4]
After FC1:    [1, 8]
After ReLU:   [1, 8]
Final output: [1, 3]
```

The numerical values are deterministic for the provided seed but are not meaningful classifications: weights are random.

## 6. PyTorch controls
- `model.eval()` selects evaluation behaviour for modules such as Dropout and BatchNorm.
- `torch.inference_mode()` disables autograd bookkeeping for inference-only work.
- They are different; use both for ordinary inference.
- `eval()` alone does not disable gradient tracking.

## 7. Exercises
1. Change the input to five values. Which layer definition must change?
2. Change FC1 to `Linear(4,16)`. Predict output shape and parameter count.
3. Why is batch dimension 1 included?
4. Why keep `model.eval()` even though this toy network has no Dropout/BatchNorm?
5. Why does inference mode not make randomly initialized weights accurate?

## Completion checklist
- [ ] Explain each dimension in `[1,4]`, `[1,8]`, `[1,3]`.
- [ ] Calculate 67 parameters total.
- [ ] Explain eval mode vs inference mode.
- [ ] Run both scripts successfully.

Next: [Lesson 2 — Image preprocessing](../lesson-02-image-preprocessing/README.md).
