import os
from torchvision import datasets, transforms
from torch.utils.data import DataLoader
import matplotlib.pyplot as plt

# Path to your dataset
data_dir = "<#paste the data dir path here>"

# Define a simple transform
transform = transforms.Compose([
    transforms.Resize((64, 64)),
    transforms.ToTensor()
])

# Load dataset
dataset = datasets.ImageFolder(root=data_dir, transform=transform)

print("Total images:", len(dataset))
print("Classes:", dataset.classes)

# Show one sample
img, label = dataset[0]
print("Sample image shape:", img.shape)
print("Label:", dataset.classes[label])

plt.imshow(img.permute(1, 2, 0))
plt.title(dataset.classes[label])
plt.show()

