# Disease Prediction AI - CodeAlpha ML Internship

A comprehensive machine learning application for predicting risks of **Heart Disease**, **Diabetes**, and **Breast Cancer** using advanced classification algorithms.

![Status](https://img.shields.io/badge/Status-Production%20Ready-success)
![Python](https://img.shields.io/badge/Python-3.11.0-blue)
![Flask](https://img.shields.io/badge/Flask-3.0.0-green)
![ML](https://img.shields.io/badge/ML%20Models-XGBoost%2C%20RF%2C%20SVM-orange)

---

## 📋 Table of Contents

- [Project Overview](#project-overview)
- [Features](#features)
- [Technical Stack](#technical-stack)
- [Quick Start (5 Minutes)](#quick-start-5-minutes)
- [Project Structure](#project-structure)
- [Machine Learning Models](#machine-learning-models)
- [API Documentation](#api-documentation)
- [Model Performance](#model-performance)
- [Deployment](#deployment)

---

## 🎯 Project Overview

**MediPredict** is an intelligent disease prediction system that analyzes medical data and predicts the risk of three major diseases:

1. **Heart Disease** - Cardiovascular risk assessment (13 features)
2. **Diabetes** - Type 2 diabetes prediction (8 features)
3. **Breast Cancer** - Malignancy detection (30 features)

The system uses **4 different machine learning algorithms** for each disease and automatically selects the best performing model.

### Objective
Predict disease risks based on medical data using classification techniques like SVM, Logistic Regression, Random Forest, and XGBoost.

### Key Applications
- Early disease detection
- Risk stratification
- Medical decision support
- Health monitoring
- Clinical research

---

## ✨ Features

### Core ML Features
- ✅ **Multi-Disease Support**: Heart Disease, Diabetes, Breast Cancer
- ✅ **4 Classification Algorithms**: Logistic Regression, Random Forest, SVM, XGBoost
- ✅ **Advanced Metrics**: Accuracy, Precision, Recall, F1-Score, ROC-AUC
- ✅ **Real-time Predictions**: Instant risk assessment
- ✅ **Confidence Scoring**: Probability-based confidence levels
- ✅ **Risk Categorization**: 4-level risk classification

### Web Application Features
- ✅ **Modern UI Design**: Responsive, gradient-based interface
- ✅ **Interactive Modal Forms**: Disease-specific input forms
- ✅ **Real-time Visualization**: Dynamic result charts
- ✅ **Input Validation**: Client and server-side validation
- ✅ **Mobile Responsive**: Works on all devices
- ✅ **Professional Layout**: Clean, medical-focused design
- ✅ **Error Handling**: User-friendly error messages

---

## 🛠 Technical Stack

### Backend
- **Framework**: Flask 3.0.0
- **Language**: Python 3.11.0
- **ML Libraries**: scikit-learn, XGBoost, pandas, numpy
- **Server**: Werkzeug (WSGI)

### Frontend
- **Markup**: HTML5
- **Styling**: CSS3 (Gradients, Flexbox, Grid)
- **Scripting**: Vanilla JavaScript (ES6+)
- **Icons**: Font Awesome 6.4.0

### Data
- **Format**: CSV
- **Size**: 1000 samples per disease
- **Features**: 8-30 medical features per disease

---

## 🚀 Quick Start (5 Minutes)

### Prerequisites
- Python 3.11.0+
- pip (Python package manager)
- Modern web browser

### Step 1: Extract ZIP
```bash
unzip disease_prediction.zip
cd disease_prediction
```

### Step 2: Create Virtual Environment
```bash
# Windows
python -m venv venv
venv\Scripts\activate

# macOS/Linux
python3 -m venv venv
source venv/bin/activate
```

### Step 3: Install Dependencies
```bash
pip install -r requirements.txt
```

### Step 4: Run Application
```bash
python app.py
```

**Expected Output**:
```
 * Serving Flask app 'app'
 * Debug mode: on
 * Running on http://127.0.0.1:5000
```

### Step 5: Open in Browser
Navigate to: **http://localhost:5000**

---

## 📁 Project Structure

```
disease_prediction/
│
├── app.py                          # Flask application
├── requirements.txt                # Dependencies
├── README.md                       # This file
│
├── data/
│   ├── generate_data.py           # Dataset generation
│   ├── heart_disease.csv          # Heart disease dataset (1000 samples)
│   ├── diabetes.csv               # Diabetes dataset (1000 samples)
│   └── breast_cancer.csv          # Cancer dataset (1000 samples)
│
├── models/
│   ├── model_training.py          # Model training script
│   ├── heart_disease_model.pkl    # Trained XGBoost model
│   ├── heart_disease_scaler.pkl   # Feature scaler
│   ├── heart_disease_features.pkl # Feature names
│   ├── diabetes_model.pkl
│   ├── diabetes_scaler.pkl
│   ├── diabetes_features.pkl
│   ├── cancer_model.pkl
│   ├── cancer_scaler.pkl
│   └── cancer_features.pkl
│
├── templates/
│   └── index.html                 # Main HTML page
│
└── static/
    ├── css/
    │   └── style.css              # Styling
    └── js/
        └── script.js              # JavaScript logic
```

---

## 🧠 Machine Learning Models

### Trained Models Comparison

| Disease | Best Model | Accuracy | Precision | Recall | F1-Score | ROC-AUC |
|---------|-----------|----------|-----------|--------|----------|---------|
| **Heart Disease** | XGBoost | 99.00% | 98.26% | 100% | 99.12% | 0.9996 |
| **Diabetes** | XGBoost | 99.50% | 99.21% | 100% | 99.60% | 1.0000 |
| **Breast Cancer** | XGBoost | 99.00% | 99.22% | 99.22% | 99.22% | 0.9993 |

### Algorithms Evaluated
1. **Logistic Regression** - Fast baseline model
2. **Random Forest** - Ensemble learning (100 trees)
3. **Support Vector Machine** - Non-linear separation
4. **XGBoost** - Gradient boosting (⭐ SELECTED)

### Feature Sets

#### Heart Disease (13 features)
- Age, Sex, Chest Pain Type
- Resting Blood Pressure, Serum Cholesterol
- Fasting Blood Sugar, Resting ECG
- Max Heart Rate, Exercise Induced Angina
- ST Depression, ST Slope
- Number of Major Vessels, Thalassemia

#### Diabetes (8 features)
- Pregnancies, Fasting Blood Glucose
- Blood Pressure, Skin Thickness
- Insulin Level, BMI
- Diabetes Pedigree Function, Age

#### Breast Cancer (30 features)
- Mean Radius, Mean Texture, Mean Perimeter
- Mean Area, Mean Smoothness, Mean Compactness
- Mean Concavity, Mean Concave Points
- Mean Symmetry, Mean Fractal Dimension
- [Additional error and worst-case features...]

---

## 💻 How to Use the Application

### 1. Home Page
- View project overview
- See supported diseases
- Learn about algorithms
- Read important disclaimer

### 2. Select Disease
Click "Analyze Risk" on any disease card:
- **Heart Disease** - Enter 13 cardiac parameters
- **Diabetes** - Enter 8 metabolic indicators
- **Breast Cancer** - Enter 30 cellular characteristics

### 3. Fill Form
- Enter medical parameters
- All fields are validated
- Ranges shown for guidance
- Real-time input validation

### 4. Get Results
- Risk Score (0-100)
- Risk Level (Low to Very High)
- Prediction (Disease Detected / Not Detected)
- Confidence percentage
- Probability breakdown

### Example Test Cases

**Heart Disease - High Risk Profile**:
```
Age: 65, Sex: 1 (Male)
Chest Pain Type: 0
Resting BP: 160, Cholesterol: 320
Max Heart Rate: 85, ST Depression: 3.5
→ Expected: High Risk (70-95/100)
```

**Diabetes - Low Risk Profile**:
```
Pregnancies: 0, Glucose: 90
Blood Pressure: 80, Skin Thickness: 20
Insulin: 80, BMI: 22, Age: 25
→ Expected: Low Risk (5-30/100)
```

**Breast Cancer - Malignant Profile**:
```
Mean Radius: 20, Mean Texture: 35
Mean Concavity: 0.2, Worst Radius: 28
Worst Concavity: 0.8, ...
→ Expected: High Risk (70-95/100)
```

---

## 🔌 API Documentation

### POST /predict
Predict disease risk

**Request**:
```json
{
  "disease": "heart_disease",
  "age": 55,
  "sex": 1,
  "cp": 2,
  "trestbps": 130,
  "chol": 250,
  ...
}
```

**Response** (Success - 200):
```json
{
  "disease": "heart_disease",
  "disease_name": "Heart Disease",
  "risk_score": 78.5,
  "risk_level": "High Risk",
  "risk_color": "#e74c3c",
  "prediction": "Disease Detected",
  "confidence": 94.2,
  "probability_positive": 94.2,
  "probability_negative": 5.8
}
```

**Response** (Error - 400/500):
```json
{
  "error": "Missing feature: age"
}
```

---

## 📊 Model Performance Details

### Training Pipeline
```
Raw Data (1000 samples)
    ↓
Train-Test Split (80-20, stratified)
    ↓
Feature Scaling (StandardScaler)
    ↓
Model Training (4 algorithms)
    ↓
Evaluation (5 metrics)
    ↓
Best Model Selection (by ROC-AUC)
    ↓
Model & Artifacts Saved
```

### Evaluation Metrics Explained

**Accuracy**: Overall correctness of predictions
```
Accuracy = (TP + TN) / (TP + TN + FP + FN)
```

**Precision**: Of predicted positives, how many are actually positive
```
Precision = TP / (TP + FP)
```

**Recall**: Of actual positives, how many are correctly identified
```
Recall = TP / (TP + FN)
```

**F1-Score**: Harmonic mean of Precision and Recall
```
F1 = 2 * (Precision * Recall) / (Precision + Recall)
```

**ROC-AUC**: Area under Receiver Operating Characteristic curve
```
Range: 0.0 to 1.0
0.5 = Random, 1.0 = Perfect
```

---

## 🎨 Frontend Architecture

### Pages
1. **Home** (`/`)
   - Hero section
   - Features overview
   - Diseases presentation
   - ML algorithms info
   - About section

2. **Disease Prediction** (Modal)
   - Disease-specific form
   - Real-time validation
   - Result visualization
   - Risk indicators
   - Probability charts

### Responsive Design
- **Desktop (1024px+)**: Full-featured layout
- **Tablet (768px-1023px)**: Optimized grid
- **Mobile (<768px)**: Single column, touch-friendly

### Color Scheme
- **Primary**: Red (#e74c3c) - Medical/Health focus
- **Secondary**: Blue (#3498db) - Trust/Professional
- **Success**: Green (#27ae60) - Low risk
- **Warning**: Orange (#f39c12) - Moderate risk
- **Danger**: Dark Red (#c0392b) - High risk

---

## 🔐 Security & Privacy

✅ **No Data Storage**: Predictions not logged or stored
✅ **Input Validation**: All inputs validated server-side
✅ **Type Checking**: Strong typing prevents errors
✅ **Error Handling**: Graceful error messages
⚠️ **Disclaimer**: Educational use only, not for medical decisions

---

## 🚀 Deployment

### Production with Gunicorn
```bash
pip install gunicorn
gunicorn -w 4 -b 0.0.0.0:5000 app:app
```

### Docker
```dockerfile
FROM python:3.11-slim
WORKDIR /app
COPY . .
RUN pip install -r requirements.txt
CMD ["gunicorn", "-w", "4", "-b", "0.0.0.0:5000", "app:app"]
```

### Environment Variables
```bash
FLASK_ENV=production
FLASK_DEBUG=False
```

---

## 📚 Technologies & Libraries

| Component | Library | Version |
|-----------|---------|---------|
| Web Framework | Flask | 3.0.0 |
| ML | scikit-learn | 1.3.2 |
| Boosting | XGBoost | 2.0.0 |
| Data | pandas | 2.1.3 |
| Numerical | numpy | 1.26.2 |
| WSGI | Werkzeug | 3.0.1 |

---

## ⚖️ Important Disclaimer

⚠️ **This tool is for educational and informational purposes only.**

- ❌ NOT a substitute for professional medical advice
- ❌ NOT a substitute for diagnosis by qualified healthcare professionals
- ❌ NOT a replacement for medical treatment
- ✅ Should be used alongside professional medical consultation
- ✅ Always consult qualified healthcare providers for medical concerns

**Use responsibly and ethically.**

---

## 📞 Troubleshooting

| Problem | Solution |
|---------|----------|
| Module not found | `pip install -r requirements.txt` |
| Port 5000 in use | Change to port 5001: `app.run(port=5001)` |
| CSS not loading | Clear browser cache or hard refresh |
| Models not loading | Re-run: `python models/model_training.py` |
| Form errors | Check browser console for validation errors |

---

## 🎓 Learning Outcomes

Through this project, you've learned:
- ✅ Multi-class classification with medical data
- ✅ Comparing multiple ML algorithms
- ✅ Feature engineering and scaling
- ✅ Model evaluation and selection
- ✅ Building REST APIs with Flask
- ✅ Frontend-backend integration
- ✅ Responsive web design
- ✅ Real-time predictions

---

## 📈 Project Status

**Status**: ✅ COMPLETE & PRODUCTION READY

- Version: 1.0.0
- Date: 2024
- Internship: CodeAlpha Machine Learning

---

## 🏆 Achievements

✅ 3 disease models trained
✅ 4 algorithms evaluated per disease
✅ Average 99%+ accuracy across diseases
✅ Modern, responsive UI
✅ Complete documentation
✅ Production-ready code
✅ Ready for deployment

---

**Created for CodeAlpha Machine Learning Internship - Task 4: Disease Prediction from Medical Data**

For more information, visit: https://www.codealpha.tech
