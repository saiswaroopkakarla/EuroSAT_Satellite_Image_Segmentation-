"""
verify_dataset.py — EuroSAT RGB dataset integrity check.

Usage:
    python utils/verify_dataset.py --data_dir data/EuroSAT_RGB
"""

import os
import argparse
import matplotlib.pyplot as plt
from torchvision import datasets, transforms

def verify(data_dir: str):
    if not os.path.exists(data_dir):
        raise FileNotFoundError(
            f"Dataset not found at '{data_dir}'.\n"
            "Run: bash utils/dataset.sh   to download it first."
        )

    transform = transforms.Compose([
        transforms.Resize((64, 64)),
        transforms.ToTensor()
    ])

    dataset = datasets.ImageFolder(root=data_dir, transform=transform)

    print(f"Total images : {len(dataset)}")
    print(f"Num classes  : {len(dataset.classes)}")
    print(f"Classes      : {dataset.classes}")

    # Per-class counts
    from collections import Counter
    counts = Counter(dataset.targets)
    print("\nPer-class image counts:")
    for idx, cls in enumerate(dataset.classes):
        print(f"  {cls:<30} {counts[idx]}")

    # Show one sample image per class
    fig, axes = plt.subplots(2, 5, figsize=(14, 6))
    axes = axes.flatten()
    shown = set()
    for img, label in dataset:
        if label not in shown:
            axes[label].imshow(img.permute(1, 2, 0).clamp(0, 1))
            axes[label].set_title(dataset.classes[label], fontsize=9)
            axes[label].axis("off")
            shown.add(label)
        if len(shown) == len(dataset.classes):
            break

    plt.suptitle("EuroSAT RGB — one sample per class", fontsize=12)
    plt.tight_layout()
    plt.savefig("outputs/dataset_preview.png", dpi=100)
    plt.show()
    print("\nSample preview saved to outputs/dataset_preview.png")


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description="Verify EuroSAT RGB dataset")
    parser.add_argument(
        "--data_dir",
        type=str,
        default="data/EuroSAT_RGB",
        help="Path to EuroSAT_RGB directory (default: data/EuroSAT_RGB)"
    )
    args = parser.parse_args()
    os.makedirs("outputs", exist_ok=True)
    verify(args.data_dir)

