import torch

tensor = torch.rand(3, 3)

print("CUDA disponible:", torch.cuda.is_available())
print(
    "Tarjeta detectada:",
    torch.cuda.get_device_name(0) if torch.cuda.is_available() else "Ninguna",
)
print(
    "Tensor en GPU:",
    tensor.to("cuda") if torch.cuda.is_available() else "No se puede mover a GPU",
)
