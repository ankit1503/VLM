# Lesson 1 — Neural-network inference fundamentals

## Learning objectives

By the end of this lesson you should be able to:
1. Explain training versus inference.
2. Explain tensors, shapes, weights and biases.
3. Calculate the output shape and parameter count of a linear layer.
4. Explain `forward()`, `eval()` and `torch.inference_mode()`.
5. Run a small model and trace tensor shapes.

## 1. What is inference?

A trained neural network contains learned parameters. Inference means using those parameters to calculate an output for new input data. During ordinary inference, parameters are not updated.

Training usually includes:
1. Forward pass: calculate a prediction.
2. Loss: compare prediction with the training target.
3. Backpropagation: calculate gradients.
4. Optimizer step: update parameters.

Inference normally includes only the forward computation and any post-processing needed to interpret the output.

## 2. What is a tensor?

A tensor is a multi-dimensional collection of numbers:
- Scalar: shape `[]`
- Vector: shape `[4]`
- Matrix: shape `[2, 4]`
- Batch of vectors: shape `[batch_size, features]`

The example model uses a batch size of 1 and four input features, so the input shape is `[1, 4]`.

## 3. Linear layer mathematics

A fully connected layer computes:

`Y = XW + b`

For input `X` with shape `[1, 4]`, a layer `Linear(4, 8)` has a weight matrix with shape `[4, 8]` and a bias with shape `[8]`. Its output is `[1, 8]`.

Parameter count:

`4 × 8 + 8 = 40`

In general, `Linear(in_features, out_features)` has:

`in_features × out_features + out_features`

trainable parameters.

## 4. ReLU

ReLU is applied element-by-element:

`ReLU(x) = max(0, x)`

Example: `[-2, 3, -1, 5]` becomes `[0, 3, 0, 5]`. It keeps positive values and replaces negative values with zero.

## 5. Model code

Run from the repository root:

```powershell
python lessons/lesson-01-inference-fundamentals/simple_inference.py
```

See [simple_inference.py](simple_inference.py). The expected shapes are:

```text
Input:       [1, 4]
After FC1:   [1, 8]
After ReLU:  [1, 8]
Final output:[1, 3]
```

The numerical values vary because the model is randomly initialized. This is a mechanics exercise, not a trained classifier.

## 6. Important PyTorch controls

- `model.eval()` switches modules such as Dropout and BatchNorm to evaluation behaviour.
- `torch.inference_mode()` disables autograd bookkeeping and is appropriate for inference-only execution.
- They are not interchangeable: use both for a normal inference run.
- `model.eval()` does not disable gradient tracking by itself.

## 7. Run the experiment and inspect parameters

```powershell
python lessons/lesson-01-inference-fundamentals/inspect_parameters.py
```

For the model in this lesson:
- FC1: 40 parameters
- FC2: 8 × 3 + 3 = 27 parameters
- Total: 67 parameters

## 8. Exercises

1. Change the input from four values to five. What else must change?
2. Change FC1 to `Linear(4, 16)`. Predict the output shape and parameter count before running.
3. Why is the batch dimension 1 rather than absent?
4. What changes if you remove `model.eval()`? In this specific network, likely no output difference, because it has no Dropout or BatchNorm. Why is it still good practice?
5. Why does `inference_mode()` not make a randomly initialized model accurate?

## 9. Completion checklist

- [ ] I can explain each dimension in `[1, 4]`, `[1, 8]`, and `[1, 3]`.
- [ ] I can calculate 67 total parameters.
- [ ] I can explain the difference between eval mode and inference mode.
- [ ] I ran both scripts successfully.

Next: [Lesson 2 — Image preprocessing](../lesson-02-image-preprocessing/README.md).
