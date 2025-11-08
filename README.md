# EuroSAT Satellite Image Segmentation

Deep Learning project for **Land Cover Classification** using the **EuroSAT** dataset.  
This repository contains Jupyter notebooks, dataset utilities, environment setup files, and model code to train and evaluate satellite image segmentation models.

---

## Repository Structure

```
EuroSAT_Satellite_Image_Segmentation-
│
├── data/                      # (Ignored in Git) Dataset is downloaded here
├── models/                    # Trained model weights, logs
├── notebooks/                 # Training & evaluation notebooks
├── utils/
│   ├── download_dataset.sh    # Auto-downloads EuroSAT dataset
│   └── verify_dataset.py      # Verifies dataset integrity
│
├── requirements.txt           # Python dependencies
├── environment_cross.yml      # Conda environment file
└── .gitignore
```

> **NOTE:** `data/` folder is excluded from the repo to avoid 1000+ files and large size.

---

##  Setup Instructions

### 1. Create Conda Environment

```
conda env create -f environment_cross.yml
conda activate euroseg
```

Or using pip:

```
pip install -r requirements.txt
```

---

## Download Dataset

Run this script to download EuroSAT automatically:

```
bash utils/download_dataset.sh
```

Dataset will be extracted into: `data/`

---

##  Verify Download

After download, verify dataset contents:

```
python utils/verify_dataset.py
```

- Verifies class directories
- Checks missing/corrupted files
- Prints dataset statistics

---

##  Training the Model

Open and run the training notebook:

```
notebooks/EuroSAT_Segmentation_Train.ipynb
```

This notebook includes:

- Data preprocessing
- Train/validation loaders
- Model architecture (U-Net)
- Loss & metrics
- Saving model checkpoints

After training completes:

```
models/
 ├── best_model.pth
 └── training_logs.json
```

---

## Output & Visualizations

The notebook generates:

- Random sample prediction vs ground-truth mask
- Loss/accuracy curves
- Segmentation overlay images



---

##  Future Enhancements

- IoU / Dice Score metrics
- Augmentation pipelines
- Fine-tuning pretrained encoders (ResNet/EfficientNet)
- Deployment using FastAPI or Gradio

---

##  Credits

Dataset: **EuroSAT** – Land Use and Land Cover Classification with Sentinel-2  
Project Developed for: **M.Tech Deep Learning Course**

---

##  Contact

Maintainer: **Sai Swaroop K(M25DE1023)**

Collaborators:

 **B Mugundhan(M25DE1037)**,
 
 **Purushothamman(M25DE1033)**,
 
 **Pranav Sri Vasthav(M25DE1069)**


GitHub:
 https://github.com/saiswaroopkakarla

Mail: m25de1023@iitj.ac.in 



