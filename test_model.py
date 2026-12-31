import torch
from model import load_model, MODEL_PATH

print("Checking model file...")
print("Model exists:", MODEL_PATH.exists())

model = load_model()

print("Model loaded successfully!")

total_params = sum(
    p.numel() for p in model.parameters()
)

print("Model device:", next(model.parameters()).device)
print("Total parameters:", f"{total_params:,}")
print("Evaluation mode:", not model.training)

# Dummy MRI input
dummy_input = torch.rand(1, 3, 128, 128)

with torch.no_grad():
    output = model(dummy_input)

print("Input shape:", dummy_input.shape)
print("Output shape:", output.shape)
print("Inference test successful!")