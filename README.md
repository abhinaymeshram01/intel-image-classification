# Intel Image Classification

A deep learning image classification project that classifies natural and urban scene images into six different categories using a custom Convolutional Neural Network (CNN).

The trained CNN model is developed using TensorFlow/Keras, saved as a `.keras` model, and integrated with a FastAPI REST API for image prediction.

---

## 📌 Project Overview

The goal of this project is to build an end-to-end image classification system capable of recognizing six different scene categories:

- Buildings
- Forest
- Glacier
- Mountain
- Sea
- Street

The project covers the complete deep learning workflow:

1. Dataset exploration
2. Image preprocessing
3. Dataset analysis
4. CNN model development
5. Model training
6. Model evaluation
7. Error analysis
8. Model saving
9. FastAPI integration
10. Image prediction through REST API

---

## 🧠 Classes

The model predicts one of the following six classes:

| Class | Description |
|---|---|
| Buildings | Images containing buildings and constructed environments |
| Forest | Images containing forests and dense vegetation |
| Glacier | Images containing glaciers, ice, or snowy landscapes |
| Mountain | Images containing mountains and mountainous landscapes |
| Sea | Images containing oceans, seas, or coastal scenes |
| Street | Images containing roads and urban street environments |

---

## 📊 Dataset

The project uses the Intel Image Classification dataset.

### Dataset Statistics

Approximately:

- Total images analyzed: **14,034**
- Image mode: **RGB**
- Most common image size: **150 × 150**
- Corrupted images: **0**

The dataset contains six scene categories.

The test set contains:

**3,000 images**

### Test Class Distribution

| Class | Test Images |
|---|---:|
| Buildings | 437 |
| Forest | 474 |
| Glacier | 553 |
| Mountain | 525 |
| Sea | 510 |
| Street | 501 |
| **Total** | **3000** |

---

## 🔍 Data Analysis

Before training, the dataset was analyzed for:

- Number of images
- Class distribution
- Image dimensions
- Image color modes
- Corrupted images
- Sample image visualization
- Image size distribution

### Image Validation

All checked images were valid.

```text
Total images checked: 14034
Corrupted images: 0
Image mode: RGB
Most common image size: 150 × 150
```

---

## 🖼️ Image Preprocessing

The images are loaded using TensorFlow/Keras utilities.

The dataset is divided into:

- Training set
- Validation set
- Test set

Images are resized to the required input dimensions before being passed to the CNN.

The model works with RGB images.

---

## 🏗️ CNN Architecture

A custom Convolutional Neural Network was developed from scratch using TensorFlow/Keras.

The CNN learns visual features progressively through convolution and pooling layers.

General architecture:

```text
Input Image
     ↓
Convolution
     ↓
Activation
     ↓
Pooling
     ↓
Convolution
     ↓
Activation
     ↓
Pooling
     ↓
Convolution
     ↓
Activation
     ↓
Pooling
     ↓
Flatten
     ↓
Dense Layer
     ↓
Output Layer
     ↓
6 Classes
```

The model does not use a pretrained image classification network.

---

## 📈 Model Performance

The final CNN achieved approximately:

```text
Test Accuracy: 83.90%
Test Loss:     0.4455
```

### Classification Report

| Class | Precision | Recall | F1-Score | Support |
|---|---:|---:|---:|---:|
| Buildings | 0.84 | 0.80 | 0.82 | 437 |
| Forest | 0.97 | 0.97 | 0.97 | 474 |
| Glacier | 0.81 | 0.83 | 0.82 | 553 |
| Mountain | 0.88 | 0.66 | 0.75 | 525 |
| Sea | 0.77 | 0.87 | 0.82 | 510 |
| Street | 0.80 | 0.91 | 0.85 | 501 |

### Overall Performance

```text
Accuracy:       0.84

Macro Average:
Precision:      0.84
Recall:         0.84
F1-Score:       0.84

Weighted Average:
Precision:      0.84
Recall:         0.84
F1-Score:       0.84
```

---

## 🔎 Error Analysis

The model performs particularly well on forest images.

The main classification challenges are between visually similar landscape categories.

The most common misclassifications were:

```text
Mountain → Sea          : 79
Mountain → Glacier      : 64
Glacier  → Sea          : 59
Street   → Buildings    : 53
Buildings → Street      : 52
Glacier  → Mountain     : 51
Sea      → Mountain     : 20
Sea      → Glacier      : 15
Sea      → Buildings    : 15
Forest   → Street       : 14
```

### Observation

The largest weakness is the **Mountain** class.

Its recall is approximately:

```text
Mountain Recall = 0.66
```

This means a significant number of actual mountain images are classified as other landscape categories, particularly sea and glacier.

This is reasonable because mountain, glacier, and sea images can have visually similar natural landscapes, colors, and textures.

---

# 🚀 FastAPI Deployment

The trained CNN model is integrated into a FastAPI application.

The API accepts an image and returns the predicted class and confidence score.

### API Architecture

```text
User
  │
  │ Upload Image
  ▼
FastAPI
  │
  ▼
Image Preprocessing
  │
  ▼
CNN Model
  │
  ▼
Prediction
  │
  ├── Predicted Class
  └── Confidence
```

---

## 📁 Project Structure

```text
intel-image-classification/
│
├── app/
│   ├── __init__.py
│   ├── main.py
│   └── model.py
│
├── models/
│   └── intel_cnn_v2.keras
│
├── .gitignore
├── README.md
└── requirements.txt
```

### File Description

| File/Directory | Purpose |
|---|---|
| `app/main.py` | FastAPI application and API endpoints |
| `app/model.py` | Model loading and prediction logic |
| `models/intel_cnn_v2.keras` | Trained CNN model |
| `requirements.txt` | Python dependencies |
| `Dockerfile` | Docker image configuration |
| `.dockerignore` | Files excluded from Docker build context |
| `.gitignore` | Files excluded from Git |
| `README.md` | Project documentation |

---

# 🛠️ Technologies Used

### Programming Language

- Python

### Deep Learning

- TensorFlow
- Keras
- Convolutional Neural Network (CNN)

### Image Processing

- Pillow

### API

- FastAPI
- Uvicorn

### Development

- Google Colab
- VS Code

---

# 💻 Local Setup

## 1. Clone the Repository

```bash
git clone https://github.com/abhinaymeshram01/intel-image-classification.git
```

Navigate into the project:

```bash
cd intel-image-classification
```

---

## 2. Create Virtual Environment

Windows:

```powershell
python -m venv .venv
```

Activate it:

```powershell
.venv\Scripts\activate
```

---

## 3. Install Dependencies

```powershell
pip install -r requirements.txt
```

---

## 4. Start FastAPI

Run:

```powershell
uvicorn app.main:app --reload
```

The API will start at:

```text
http://127.0.0.1:8000
```

---

# 📖 API Documentation

FastAPI automatically provides interactive Swagger documentation.

Open:

```text
http://127.0.0.1:8000/docs
```

You can upload an image and test the prediction endpoint directly from Swagger UI.

---

# 🔮 Example Prediction

Example input:

```text
mountain.jpg
```

Example response:

```json
{
    "predicted_class": "mountain",
    "confidence": 0.86
}
```

The exact confidence and prediction depend on the input image.

---

# 🧪 Testing the Model

A sample image can be passed to the prediction function locally.

The model performs the following steps:

```text
Input Image
     ↓
Open Image
     ↓
Resize Image
     ↓
Convert to Array
     ↓
Normalize / Preprocess
     ↓
CNN Prediction
     ↓
Find Highest Probability
     ↓
Return Class + Confidence
```

---

# 📦 Model

The trained model is stored as:

```text
models/intel_cnn_v2.keras
```

The model is loaded by the FastAPI application when the application starts.

---

# ⚠️ Limitations

The model achieves approximately **84% test accuracy**, so it will not classify every image correctly.

Main limitations include:

- Confusion between mountain and glacier images
- Confusion between mountain and sea images
- Confusion between buildings and street scenes
- No pretrained transfer-learning model is used
- Performance may vary depending on image quality and composition
- The model is trained only on the six dataset categories

---

# 🔧 Possible Future Improvements

The project could be improved by:

- Using data augmentation
- Increasing training data
- Hyperparameter tuning
- Adding Batch Normalization
- Adding Dropout
- Using learning-rate scheduling
- Training for more epochs with appropriate callbacks
- Using transfer learning
- Comparing CNN performance with pretrained models such as MobileNet, ResNet, or EfficientNet
- Adding a Streamlit frontend
- Deploying the API to a cloud platform
- Adding automated testing
- Adding CI/CD
- Monitoring model performance in production
- Add a Streamlit frontend
- Containerize the FastAPI application using Docker
- Deploy the API to a cloud platform
- Add automated testing
- Add CI/CD
- Add model monitoring
- Add production logging 

---

# 🎯 Learning Outcomes

This project demonstrates practical knowledge of:

- Image classification
- CNN architecture
- TensorFlow/Keras
- Image preprocessing
- Train/validation/test splitting
- Model evaluation
- Precision, recall and F1-score
- Confusion matrix analysis
- Model serialization
- REST API development
- FastAPI
- Basic ML/DL deployment concepts

---

# 👨‍💻 Author

**Abhinay Meshram**

B.Sc. Information Technology

Interested in:

- Machine Learning
- Deep Learning
- Generative AI
- NLP
- AI Engineering
- Model Deployment

---

# ⭐ Project Summary

This project demonstrates an end-to-end deep learning image classification pipeline:

```text
Intel Image Dataset
        ↓
Data Analysis
        ↓
Image Preprocessing
        ↓
Custom CNN
        ↓
Model Training
        ↓
Model Evaluation
        ↓
83.90% Test Accuracy
        ↓
Saved Keras Model
        ↓
FastAPI
        ↓
Image Classification API
```

The project focuses on building a CNN from scratch and deploying the trained model through a FastAPI REST API.
