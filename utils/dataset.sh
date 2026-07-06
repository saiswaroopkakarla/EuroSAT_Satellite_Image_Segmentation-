#!/bin/bash
# Downloads and extracts the EuroSAT RGB dataset from Zenodo (~90 MB zip)
# Usage: bash utils/dataset.sh
# Run from the project root directory.

# Create data folder
mkdir -p data && cd data

echo "Downloading EuroSAT RGB dataset..."
wget https://zenodo.org/records/7711810/files/EuroSAT_RGB.zip -O EuroSAT_RGB.zip

echo "Extracting..."
unzip -q EuroSAT_RGB.zip

echo "Cleaning up zip..."
rm EuroSAT_RGB.zip

echo "Done. Dataset extracted to: data/EuroSAT_RGB/"
echo "Classes available:"
ls EuroSAT_RGB/
