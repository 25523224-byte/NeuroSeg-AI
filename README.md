
<div align="center">

# 🧠 NeuroSeg AI

### Beyond the visible.

**Deep Learning-Based Brain MRI Segmentation using U-Net**

![Version](https://img.shields.io/badge/Version-2.5-003A6C)
![Python](https://img.shields.io/badge/Python-3.13-336657)
![PyTorch](https://img.shields.io/badge/PyTorch-Deep_Learning-7BA1A0)
![Streamlit](https://img.shields.io/badge/Streamlit-Web_App-003A6C)
![Status](https://img.shields.io/badge/Status-MVP_Completed-336657)
![Purpose](https://img.shields.io/badge/Purpose-Educational_Research-D8B986)

*Exploring the intersection of artificial intelligence, medical imaging, and responsible innovation.*

</div>

---

## 01. Project Overview

NeuroSeg AI is an educational artificial intelligence application designed to explore automated brain MRI segmentation using supervised deep learning.

The application utilizes a U-Net convolutional neural network to identify and highlight regions associated with annotated abnormalities in brain MRI images.

By integrating deep learning, computer vision, interactive visualization, and human-readable explanations, NeuroSeg AI aims to make medical image segmentation more accessible to both technical and non-technical audiences.

This project demonstrates an end-to-end machine learning workflow, from dataset preparation and model training to evaluation and interactive application development.

> **Important:** NeuroSeg AI is an educational research prototype. It is not a clinically validated medical device and must not be used for diagnosis or treatment decisions.

---

## 02. Project Highlights

| Indicator | Result |
|---|---:|
| Total MRI slices | 3,929 |
| Total patients | 110 |
| Trainable parameters | 1,928,417 |
| Test Dice Score | 65.67% |
| Test IoU | 48.89% |
| Model architecture | U-Net |
| Application version | V2.5 |

---

## 03. Key Features

### MRI Segmentation Workspace

- MRI image upload in TIFF, TIF, and PNG formats.
- Automated image preprocessing.
- U-Net-based segmentation inference.
- Binary segmentation mask generation.
- Original MRI and segmentation overlay visualization.
- Pixel-level quantitative analysis.
- Segmentation probability heatmap.
- Downloadable segmentation mask.

### Human-Readable Segmentation Summary

- Dynamic, rule-based explanations of segmentation results.
- Accessible explanations of pixels and predicted image area.
- Illustrative pixel-grid visualization.
- Predicted area progress indicator.
- Technical details for advanced users.
- Contextual explanations of model limitations.

### Model Performance Dashboard

- Test evaluation metrics.
- Interactive training and validation curves.
- Dataset distribution visualization.
- Slice-level performance analysis.
- Qualitative segmentation results.
- Downloadable evaluation and training data.

### Educational Research Workspace

- AI methodology overview.
- Interactive U-Net architecture diagram.
- Model training configuration.
- End-to-end segmentation workflow.
- Responsible AI and model limitations.

---

## 04. Artificial Intelligence Methodology

NeuroSeg AI applies supervised deep learning to a binary semantic segmentation task.

| Component | Method |
|---|---|
| AI domain | Computer Vision |
| Learning paradigm | Supervised Learning |
| Learning approach | Deep Learning |
| Task | Semantic Segmentation |
| Classification level | Pixel-wise Classification |
| Model | U-Net |
| Output | Binary Segmentation Mask |
| Framework | PyTorch |

Unlike conventional image classification, which assigns a label to an entire image, semantic segmentation assigns a prediction to individual pixels.

The model learns from paired MRI images and annotated segmentation masks.

Each output pixel represents one of two predicted classes:

- **Class 0:** Background.
- **Class 1:** Annotated abnormality region.

---

## 05. Model Architecture

NeuroSeg AI implements a two-dimensional U-Net architecture with an encoder, bottleneck, decoder, and skip connections.

```mermaid
flowchart TD
    A["Input MRI: 3 × 128 × 128"]
    B["Encoder 1: 32 Channels"]
    C["Encoder 2: 64 Channels"]
    D["Encoder 3: 128 Channels"]
    E["Bottleneck: 256 Channels"]
    F["Decoder 3: 128 Channels"]
    G["Decoder 2: 64 Channels"]
    H["Decoder 1: 32 Channels"]
    I["Output: 1 × 128 × 128"]
    J["Sigmoid Activation"]
    K["Binary Segmentation Mask"]

    A --> B --> C --> D --> E
    E --> F --> G --> H --> I
    I --> J --> K

    B -. Skip Connection .-> H
    C -. Skip Connection .-> G
    D -. Skip Connection .-> F
```

### Architecture Specifications

| Component | Specification |
|---|---|
| Input channels | 3 |
| Output channels | 1 |
| Input resolution | 128 × 128 |
| Encoder channels | 32, 64, 128 |
| Bottleneck channels | 256 |
| Decoder channels | 128, 64, 32 |
| Activation | ReLU |
| Normalization | Batch Normalization |
| Upsampling | Transposed Convolution |
| Trainable parameters | 1,928,417 |
| Prediction threshold | 0.50 |

The encoder extracts hierarchical image features, while the decoder reconstructs spatial information to generate a pixel-level prediction.

Skip connections help preserve spatial details that may otherwise be lost during downsampling.

---

## 06. Dataset and Preprocessing

### Dataset

The model was developed using the publicly accessible LGG MRI Segmentation dataset.

The dataset contains brain MRI images and corresponding manually annotated FLAIR abnormality segmentation masks.

- Total patients: 110
- Total MRI slices: 3,929
- Original image resolution: 256 × 256
- Processed image resolution: 128 × 128

Dataset source:

[LGG MRI Segmentation Dataset - Kaggle](https://www.kaggle.com/datasets/mateuszbuda/lgg-mri-segmentation)

### Patient-Level Dataset Splitting

| Dataset | Patients | MRI Slices |
|---|---:|---:|
| Training | 77 | 2,750 |
| Validation | 16 | 618 |
| Testing | 17 | 561 |
| **Total** | **110** | **3,929** |

Patient-level splitting was implemented to prevent images from the same patient from appearing across different dataset partitions.

No patient overlap was found between the training, validation, and testing sets.

### Preprocessing Pipeline

1. Load MRI images and corresponding masks.
2. Convert MRI images to RGB format.
3. Resize images to 128 × 128 pixels.
4. Normalize image values to the range [0, 1].
5. Resize masks using nearest-neighbor interpolation.
6. Convert masks into binary representations.
7. Convert processed images and masks into PyTorch tensors.

---

## 07. Training Configuration

Model training was conducted using Google Colab with GPU acceleration.

| Parameter | Configuration |
|---|---|
| Training platform | Google Colab |
| GPU | NVIDIA Tesla T4 |
| Epochs | 10 |
| Batch size | 16 |
| Optimizer | Adam |
| Learning rate | 0.001 |
| Loss function | BCE + Dice Loss |
| Checkpoint criterion | Minimum validation loss |
| Best checkpoint | Epoch 8 |
| Best validation loss | 0.3178 |

The training objective combines Binary Cross-Entropy Loss and Dice Loss with equal weighting.

$$
L_{total} = 0.5L_{BCE} + 0.5L_{Dice}
$$

Binary Cross-Entropy evaluates pixel-level prediction errors, while Dice Loss encourages spatial overlap between predicted and reference segmentation masks.

### Training History

<div align="center">

<img src="assets/loss_curve.png" width="85%" alt="Training and Validation Loss">

*Figure 1. Training and validation loss.*

<img src="assets/dice_curve.png" width="85%" alt="Training and Validation Dice Score">

*Figure 2. Training and validation Dice Score.*

</div>

The best model checkpoint was selected at epoch 8 based on minimum validation loss. The highest validation Dice Score occurred at epoch 4.

The divergence between training and validation performance indicates potential overfitting and highlights opportunities for future model improvement.

---

## 08. Model Evaluation

The selected checkpoint was evaluated on an independent patient-level test partition containing 561 MRI slices from 17 patients.

### Pixel-Level Evaluation

| Metric | Test Result |
|---|---:|
| Dice Score | 65.67% |
| Intersection over Union (IoU) | 48.89% |
| Precision | 80.34% |
| Recall | 55.54% |
| Pixel Accuracy | 99.21% |

### Slice-Level Evaluation

| Metric | Result |
|---|---:|
| Positive MRI slices | 224 |
| Negative MRI slices | 337 |
| Mean positive-slice Dice | 57.26% |
| Mean positive-slice IoU | 47.33% |
| Negative-slice false positive rate | 15.13% |
| False positive slices | 51 |

### Performance Interpretation

The model demonstrates an ability to identify regions associated with annotated MRI abnormalities, although its segmentation performance remains imperfect.

Precision is higher than recall, indicating that the model tends to miss a proportion of annotated abnormality pixels.

Pixel accuracy should be interpreted cautiously because background pixels dominate the dataset.

Dice Score, IoU, recall, and slice-level metrics provide more informative perspectives on segmentation performance.

The reported results represent internal test-set evaluation and do not establish clinical reliability or external generalizability.

---

## 09. Application Workflow

```mermaid
flowchart TD
    A["MRI Image Upload"]
    B["Image Preprocessing"]
    C["U-Net Model Inference"]
    D["Sigmoid Probability Map"]
    E["Thresholding at 0.50"]
    F["Binary Segmentation Mask"]
    G["Segmentation Overlay"]
    H["Quantitative Analysis"]
    I["Human-Readable Summary"]
    J["Result Visualization and Export"]

    A --> B --> C --> D --> E --> F
    F --> G
    F --> H
    H --> I
    D --> J
    G --> J
    I --> J
```

The application performs inference using a previously trained model checkpoint.

Model retraining is not required when users upload an image.

---

## 10. Technology Stack

| Technology | Purpose |
|---|---|
| Python | Core programming language |
| PyTorch | Deep learning and model inference |
| OpenCV | Image preprocessing and visualization |
| NumPy | Numerical and pixel-level computation |
| Pandas | Evaluation data processing |
| Altair | Interactive data visualization |
| Matplotlib | Training and evaluation plots |
| Graphviz | Architecture visualization |
| Streamlit | Interactive web application |
| HTML and CSS | Custom user interface |
| Google Colab | GPU-based model training |
| VS Code | Application development |

---

## 11. Project Structure

```text
NeuroSeg-AI/
│
├── .streamlit/
│   └── config.toml
│
├── assets/
│   ├── dice_curve.png
│   ├── loss_curve.png
│   ├── segmentation_results.png
│   └── style.css
│
├── models/
│   └── best_model.pth
│
├── pages/
│   ├── 1_Model_Performance.py
│   └── 2_About.py
│
├── results/
│   ├── test_results.csv
│   └── training_history.csv
│
├── app.py
├── mri_segmentation.py
├── model.py
├── utils.py
├── ui_components.py
├── test_model.py
├── requirements.txt
├── .gitignore
└── README.md
```

### Core Application Files

| File | Responsibility |
|---|---|
| `app.py` | Application entry point and navigation |
| `mri_segmentation.py` | MRI segmentation workspace |
| `model.py` | U-Net architecture and model loading |
| `utils.py` | Preprocessing, inference, and result interpretation |
| `ui_components.py` | Reusable interface components |
| `test_model.py` | Model loading and inference verification |
| `assets/style.css` | Custom visual design system |

---

## 12. Installation and Usage

### Prerequisites

- Python 3.13
- Git
- Internet connection for dependency installation
- A compatible pretrained model checkpoint

The application was developed and functionally tested on Windows using Python 3.13.14 and CPU-based PyTorch.

### Step 1: Clone the Repository

```bash
git clone <repository-url>
cd NeuroSeg-AI
```

Replace `<repository-url>` with the actual GitHub repository URL.

### Step 2: Create a Virtual Environment

```bash
python -m venv .venv
```

### Step 3: Activate the Virtual Environment

Windows PowerShell:

```powershell
.\.venv\Scripts\Activate.ps1
```

Linux or macOS:

```bash
source .venv/bin/activate
```

### Step 4: Install Dependencies

```bash
python -m pip install -r requirements.txt
```

### Step 5: Verify Dependencies

```bash
python -m pip check
```

### Step 6: Verify Model Loading

```bash
python test_model.py
```

Ensure that the pretrained model checkpoint is available at:

```text
models/best_model.pth
```

### Step 7: Launch the Application

```bash
python -m streamlit run app.py
```

Alternatively, Windows users can launch the application without activating the virtual environment:

```powershell
.\.venv\Scripts\python.exe -m streamlit run app.py
```

Open the local application at:

http://localhost:8501

The pinned dependencies reflect the tested Windows environment. Installation on other operating systems or cloud platforms may require adjustments.

---

## 13. User Guide

1. Open the MRI Segmentation workspace.
2. Upload a compatible three-channel MRI image.
3. Review the uploaded image preview.
4. Select **Run AI Segmentation**.
5. Explore the original image, predicted mask, and segmentation overlay.
6. Review quantitative metrics and the human-readable summary.
7. Explore the segmentation probability heatmap.
8. Download the predicted segmentation mask if required.

The Model Performance and About NeuroSeg AI pages provide additional technical and educational information.

---

## 14. Responsible AI and Limitations

NeuroSeg AI was developed with an emphasis on transparency, accessibility, and responsible artificial intelligence.

### Intended Use

- Educational demonstrations.
- Academic machine learning exploration.
- Computer vision research prototypes.
- Learning about medical image segmentation.
- Interactive visualization of deep learning predictions.

### Model Limitations

- The model processes individual two-dimensional MRI slices rather than complete three-dimensional scans.
- Predictions depend on compatibility with the training dataset's image representation.
- Image resizing may reduce spatial detail.
- The model may produce false positive and false negative predictions.
- The probability map is not a calibrated measure of clinical confidence.
- Predicted image area does not represent physical tumor size or volume.
- The model has not undergone external clinical validation.
- Generalization to other MRI datasets and acquisition protocols remains unverified.

A segmentation result containing no highlighted pixels does not establish the absence of a tumor or other abnormality.

### Data Privacy

Users should only upload publicly available, appropriately de-identified, or otherwise authorized MRI images.

Sensitive patient information should not be uploaded to this educational application.

### Medical Disclaimer

NeuroSeg AI is not intended for medical diagnosis, clinical decision-making, treatment planning, or replacement of professional medical expertise.

---

## 15. Future Development

Potential improvements include:

- Data augmentation and regularization.
- Extended model training and hyperparameter optimization.
- Higher-resolution image segmentation.
- Improved recall and false positive reduction.
- External dataset validation.
- Prediction uncertainty estimation.
- Three-dimensional MRI segmentation.
- Explainable AI exploration.
- Improved accessibility and deployment portability.

These developments represent future research directions rather than currently implemented features.

---

## 16. Developer

<div align="center">

### Madina Nurbaiti

**Undergraduate Informatics Student**

International Program

Faculty of Industrial Technology

Universitas Islam Indonesia

*Exploring artificial intelligence through research, technology, and responsible innovation.*

</div>

---

## 17. References and Acknowledgments

1. Ronneberger, O., Fischer, P., & Brox, T. (2015). *U-Net: Convolutional Networks for Biomedical Image Segmentation.*

   https://arxiv.org/abs/1505.04597

2. Buda, M. *LGG MRI Segmentation Dataset.*

   https://www.kaggle.com/datasets/mateuszbuda/lgg-mri-segmentation

3. PyTorch Documentation.

   https://pytorch.org/docs/

4. Streamlit Documentation.

   https://docs.streamlit.io/

5. OpenCV Documentation.

   https://docs.opencv.org/

6. Altair Documentation.

   https://altair-viz.github.io/

---

## Data Attribution and Licensing

This project uses the LGG MRI Segmentation
dataset published by Mateusz Buda, sourced
from The Cancer Imaging Archive (TCIA).

Dataset license: CC BY-NC-SA 4.0

https://creativecommons.org/licenses/by-nc-sa/4.0/

This project is intended for non-commercial
educational and research purposes.

The pretrained model checkpoint and qualitative MRI
visualizations are not currently distributed in this
repository, pending redistribution review.

A compatible model checkpoint must be placed at
models/best_model.pth before running segmentation.

<div align="center">

### NeuroSeg AI

**Precision · Research · Innovation**

Developed by Madina Nurbaiti | 2026

Educational Research Prototype

</div>