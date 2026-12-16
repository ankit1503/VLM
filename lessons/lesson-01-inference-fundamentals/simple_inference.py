"""A tiny, randomly initialized network for learning inference.
Run from repo root: python lessons/lesson-01-inference-fundamentals/simple_inference.py
"""
import torch
from torch import nn


class SimpleModel(nn.Module):
    def __init__(self) -> None:
        super().__init__()
        self.fc1 = nn.Linear(4, 8)
        self.relu = nn.ReLU()
        self.fc2 = nn.Linear(8, 3)

    def forward(self, x: torch.Tensor) -> torch.Tensor:
        print("Input shape:   ", tuple(x.shape))
        x = self.fc1(x)
        print("After FC1:     ", tuple(x.shape))
        x = self.relu(x)
        print("After ReLU:    ", tuple(x.shape))
        x = self.fc2(x)
        print("Final output:  ", tuple(x.shape))
        return x


def main() -> None:
    torch.manual_seed(7)
    model = SimpleModel()
    model.eval()
    sample = torch.tensor([[2.0, 3.0, 4.0, 5.0]])

    with torch.inference_mode():
        logits = model(sample)

    print("\nRaw scores (logits):")
    print(logits)
    print("Predicted class index:", torch.argmax(logits, dim=1).item())
    print("Parameter count:", sum(p.numel() for p in model.parameters()))


if __name__ == "__main__":
    main()
