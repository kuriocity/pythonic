"""
PyTorch — Deep Learning
------------------------
The most popular deep learning framework. Think of it as NumPy + GPU + autograd.
Run: source .venv/bin/activate && python 16_pytorch.py
"""

import torch
import torch.nn as nn
import torch.optim as optim
from torch.utils.data import DataLoader, TensorDataset

# ============================================================
# 1. TENSORS — NumPy arrays on steroids
# ============================================================
print("Tensors (like NumPy arrays but with GPU + autograd):")

# Creation
a = torch.tensor([1, 2, 3, 4, 5], dtype=torch.float32)
b = torch.zeros(3, 3)
c = torch.ones(2, 4)
d = torch.randn(3, 3)  # Normal distribution
e = torch.arange(0, 10, 2)

print(f"  1D tensor: {a}")
print(f"  Zeros: {b}")
print(f"  Random:\n{d}")

# Shape
print(f"  Shape: {a.shape}")
print(f"  dtype: {a.dtype}")
print(f"  device: {a.device}")  # cpu or cuda

# ============================================================
# 2. OPERATIONS — same API as NumPy!
# ============================================================
print("\nOperations (NumPy-compatible):")

x = torch.tensor([1.0, 2.0, 3.0])
y = torch.tensor([4.0, 5.0, 6.0])

print(f"  x + y = {x + y}")
print(f"  x * y = {x * y}")       # Element-wise
print(f"  x @ y = {x @ y}")       # Dot product (32)
print(f"  x.mean() = {x.mean()}")
print(f"  x.reshape(1, 3) shape: {x.reshape(1, 3).shape}")

# Reshape
m = torch.arange(12).reshape(3, 4)
print(f"  Reshaped:\n{m}")

# ============================================================
# 3. AUTOGRAD — automatic differentiation (THE key feature)
# ============================================================
print("\nAutograd (automatic differentiation):")

# requires_grad=True tells PyTorch to track operations
x = torch.tensor(2.0, requires_grad=True)
y = x ** 3 + 2 * x ** 2 + x  # y = x³ + 2x² + x

y.backward()  # Compute gradients

print(f"  y = x³ + 2x² + x, x=2")
print(f"  y = {y.item()}")
print(f"  dy/dx = {x.grad.item()}")  # 3x² + 4x + 1 = 21

# Gradient with multiple variables
w = torch.tensor(1.0, requires_grad=True)
b = torch.tensor(0.0, requires_grad=True)
x_data = torch.tensor([1, 2, 3, 4, 5], dtype=torch.float32)
y_data = torch.tensor([2, 4, 6, 8, 10], dtype=torch.float32)

# Simple linear regression
y_pred = w * x_data + b
loss = ((y_pred - y_data) ** 2).mean()

loss.backward()
print(f"\n  Linear regression:")
print(f"  Loss: {loss.item():.4f}")
print(f"  dw: {w.grad.item():.4f}")
print(f"  db: {b.grad.item():.4f}")

# ============================================================
# 4. nn.Module — building neural networks
# ============================================================
print("\nNeural Network (nn.Module):")

class SimpleNet(nn.Module):
    def __init__(self):
        super().__init__()
        self.layers = nn.Sequential(
            nn.Linear(4, 16),    # Input: 4 features, Hidden: 16
            nn.ReLU(),
            nn.Linear(16, 8),
            nn.ReLU(),
            nn.Linear(8, 3)      # Output: 3 classes
        )

    def forward(self, x):
        return self.layers(x)

model = SimpleNet()
print(f"  Model architecture:\n{model}")

# Count parameters
total_params = sum(p.numel() for p in model.parameters())
trainable_params = sum(p.numel() for p in model.parameters() if p.requires_grad)
print(f"  Total params: {total_params}")
print(f"  Trainable params: {trainable_params}")

# ============================================================
# 5. TRAINING LOOP — the standard pattern
# ============================================================
print("\nTraining loop (Iris dataset):")

from sklearn.datasets import load_iris
from sklearn.model_selection import train_test_split
from sklearn.preprocessing import StandardScaler

# Load and prepare data
iris = load_iris()
X = torch.tensor(iris.data, dtype=torch.float32)
y = torch.tensor(iris.target, dtype=torch.long)

# Split
X_train, X_test, y_train, y_test = train_test_split(X.numpy(), y.numpy(), test_size=0.2, random_state=42)
X_train, X_test = torch.tensor(X_train, dtype=torch.float32), torch.tensor(X_test, dtype=torch.float32)
y_train, y_test = torch.tensor(y_train, dtype=torch.long), torch.tensor(y_test, dtype=torch.long)

# Scale
scaler = StandardScaler()
X_train = torch.tensor(scaler.fit_transform(X_train), dtype=torch.float32)
X_test = torch.tensor(scaler.transform(X_test), dtype=torch.float32)

# Create DataLoader
train_dataset = TensorDataset(X_train, y_train)
train_loader = DataLoader(train_dataset, batch_size=16, shuffle=True)

# Initialize model, loss, optimizer
model = SimpleNet()
criterion = nn.CrossEntropyLoss()
optimizer = optim.Adam(model.parameters(), lr=0.01)

# Training loop
epochs = 50
for epoch in range(epochs):
    model.train()
    total_loss = 0

    for batch_X, batch_y in train_loader:
        optimizer.zero_grad()       # Reset gradients
        outputs = model(batch_X)    # Forward pass
        loss = criterion(outputs, batch_y)  # Compute loss
        loss.backward()             # Backward pass
        optimizer.step()            # Update weights
        total_loss += loss.item()

    if (epoch + 1) % 10 == 0:
        avg_loss = total_loss / len(train_loader)
        print(f"  Epoch {epoch+1}/{epochs}, Loss: {avg_loss:.4f}")

# Evaluate
model.eval()
with torch.no_grad():
    outputs = model(X_test)
    _, predicted = torch.max(outputs, 1)
    accuracy = (predicted == y_test).float().mean()
    print(f"  Test accuracy: {accuracy:.2%}")

# ============================================================
# 6. COMMON LAYERS — building blocks
# ============================================================
print("\nCommon layers:")

layers = {
    'Linear': nn.Linear(10, 5),
    'Conv2d': nn.Conv2d(3, 16, kernel_size=3, padding=1),
    'BatchNorm1d': nn.BatchNorm1d(10),
    'Dropout': nn.Dropout(0.2),
    'LSTM': nn.LSTM(input_size=10, hidden_size=20, num_layers=2),
    'Transformer': nn.TransformerEncoderLayer(d_model=16, nhead=4),
}

for name, layer in layers.items():
    print(f"  {name}: {layer}")

# ============================================================
# 7. COMMON LOSS FUNCTIONS & OPTIMIZERS
# ============================================================
print("\nLoss functions & optimizers:")

losses = {
    'CrossEntropyLoss (classification)': nn.CrossEntropyLoss(),
    'MSELoss (regression)': nn.MSELoss(),
    'BCELoss (binary)': nn.BCELoss(),
    'L1Loss (MAE)': nn.L1Loss(),
}

for name, loss in losses.items():
    print(f"  {name}: {loss}")

optimizers = {
    'SGD': optim.SGD(model.parameters(), lr=0.01),
    'Adam': optim.Adam(model.parameters(), lr=0.001),
    'AdamW': optim.AdamW(model.parameters(), lr=0.001),
    'RMSprop': optim.RMSprop(model.parameters(), lr=0.01),
}

for name, opt in optimizers.items():
    print(f"  {name}: {opt}")

# ============================================================
# 8. GPU ACCELERATION — one line to move to GPU
# ============================================================
print("\nGPU:")
device = torch.device('cuda' if torch.cuda.is_available() else 'cpu')
print(f"  Device: {device}")

# Move model and data to GPU
model.to(device)
X_train_gpu = X_train.to(device)

if device.type == 'cuda':
    print(f"  GPU name: {torch.cuda.get_device_name(0)}")
    print(f"  GPU memory: {torch.cuda.get_device_properties(0).total_mem / 1024**3:.1f} GB")

# ============================================================
# 9. SAVE & LOAD MODELS
# ============================================================
print("\nSave/Load:")

# Save model state dict (recommended)
torch.save(model.state_dict(), 'model_weights.pth')

# Load
loaded_model = SimpleNet()
loaded_model.load_state_dict(torch.load('model_weights.pth', weights_only=True))
loaded_model.eval()
print("  Model saved and loaded!")

# ============================================================
# 10. QUICK EXAMPLE: Image-like CNN
# ============================================================
print("\nCNN example (image classification):")

class SimpleCNN(nn.Module):
    def __init__(self):
        super().__init__()
        self.features = nn.Sequential(
            nn.Conv2d(1, 16, 3, padding=1),   # 1 channel -> 16 channels
            nn.ReLU(),
            nn.MaxPool2d(2),                    # Halve spatial dims
            nn.Conv2d(16, 32, 3, padding=1),
            nn.ReLU(),
            nn.MaxPool2d(2),
        )
        self.classifier = nn.Sequential(
            nn.Flatten(),
            nn.Linear(32 * 7 * 7, 128),
            nn.ReLU(),
            nn.Linear(128, 10)  # 10 classes (MNIST)
        )

    def forward(self, x):
        x = self.features(x)
        x = self.classifier(x)
        return x

cnn = SimpleCNN()
dummy_input = torch.randn(1, 1, 28, 28)  # Batch of 1, 1 channel, 28x28
output = cnn(dummy_input)
print(f"  Input shape: {dummy_input.shape}")
print(f"  Output shape: {output.shape}")
print(f"  Output (logits): {output.detach().numpy().round(2)}")

# ============================================================
# CLEANUP
# ============================================================
import os
for f in ['model_weights.pth']:
    if os.path.exists(f):
        os.remove(f)

if __name__ == "__main__":
    print("\n✅ All PyTorch examples done!")
    print("\nNext steps:")
    print("  - Try MNIST: torchvision.datasets.MNIST")
    print("  - Try Hugging Face transformers for NLP")
    print("  - Try torchvision.models for pretrained models")
