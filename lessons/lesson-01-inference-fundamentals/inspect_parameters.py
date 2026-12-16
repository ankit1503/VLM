"""Inspect the trainable parameters in the Lesson 1 toy network."""
from torch import nn


class SimpleModel(nn.Module):
    def __init__(self) -> None:
        super().__init__()
        self.fc1 = nn.Linear(4, 8)
        self.relu = nn.ReLU()
        self.fc2 = nn.Linear(8, 3)

    def forward(self, x):
        return self.fc2(self.relu(self.fc1(x)))


def main() -> None:
    model = SimpleModel()
    total = 0
    for name, parameter in model.named_parameters():
        count = parameter.numel()
        total += count
        print(f"{name:12s} shape={tuple(parameter.shape)!s:12s} parameters={count}")
    print("Total parameters:", total)


if __name__ == "__main__":
    main()
