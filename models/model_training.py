import pandas as pd
import numpy as np
import pickle
import os
from sklearn.model_selection import train_test_split
from sklearn.preprocessing import StandardScaler
from sklearn.linear_model import LogisticRegression
from sklearn.ensemble import RandomForestClassifier
from sklearn.svm import SVC
from xgboost import XGBClassifier
from sklearn.metrics import (
    accuracy_score, precision_score, recall_score, f1_score,
    roc_auc_score, classification_report
)
import warnings
warnings.filterwarnings('ignore')

data_path = os.path.join(os.path.dirname(__file__), '../data')
model_path = os.path.dirname(__file__)

# Diseases to predict
DISEASES = ['heart_disease', 'diabetes', 'cancer']
DISEASE_NAMES = {
    'heart_disease': 'Heart Disease',
    'diabetes': 'Diabetes',
    'cancer': 'Breast Cancer'
}
DATASET_FILES = {
    'heart_disease': 'heart_disease.csv',
    'diabetes': 'diabetes.csv',
    'cancer': 'breast_cancer.csv'
}

print("\n" + "="*80)
print("DISEASE PREDICTION MODEL - TRAINING PIPELINE")
print("="*80)

results_summary = {}

for disease in DISEASES:
    print(f"\n{'='*80}")
    print(f"Training models for: {DISEASE_NAMES[disease].upper()}")
    print(f"{'='*80}")
    
    # Load dataset
    df = pd.read_csv(os.path.join(data_path, DATASET_FILES[disease]))
    X = df.drop(disease, axis=1)
    y = df[disease]
    
    print(f"\nDataset: {len(df)} samples, {len(X.columns)} features")
    print(f"Class Distribution: {disease}=1: {sum(y)}, {disease}=0: {len(y) - sum(y)}")
    
    # Split data
    X_train, X_test, y_train, y_test = train_test_split(
        X, y, test_size=0.2, random_state=42, stratify=y
    )
    
    # Scale features
    scaler = StandardScaler()
    X_train_scaled = scaler.fit_transform(X_train)
    X_test_scaled = scaler.transform(X_test)
    
    # Store feature names
    feature_names = list(X.columns)
    
    # Define models
    models = {
        'Logistic Regression': LogisticRegression(max_iter=1000, random_state=42),
        'Random Forest': RandomForestClassifier(n_estimators=100, max_depth=15, random_state=42),
        'Support Vector Machine': SVC(kernel='rbf', probability=True, random_state=42),
        'XGBoost': XGBClassifier(n_estimators=100, max_depth=6, random_state=42, verbosity=0)
    }
    
    best_model = None
    best_score = 0
    best_model_name = None
    disease_results = {}
    
    for model_name, model in models.items():
        print(f"\n  Training {model_name}...")
        
        # Train
        model.fit(X_train_scaled, y_train)
        
        # Predict
        y_pred = model.predict(X_test_scaled)
        y_pred_proba = model.predict_proba(X_test_scaled)[:, 1]
        
        # Evaluate
        accuracy = accuracy_score(y_test, y_pred)
        precision = precision_score(y_test, y_pred)
        recall = recall_score(y_test, y_pred)
        f1 = f1_score(y_test, y_pred)
        roc_auc = roc_auc_score(y_test, y_pred_proba)
        
        disease_results[model_name] = {
            'accuracy': accuracy,
            'precision': precision,
            'recall': recall,
            'f1_score': f1,
            'roc_auc': roc_auc,
            'model': model
        }
        
        print(f"    Accuracy:  {accuracy:.4f}")
        print(f"    Precision: {precision:.4f}")
        print(f"    Recall:    {recall:.4f}")
        print(f"    F1-Score:  {f1:.4f}")
        print(f"    ROC-AUC:   {roc_auc:.4f}")
        
        if roc_auc > best_score:
            best_score = roc_auc
            best_model = model
            best_model_name = model_name
    
    print(f"\n  ✓ Best Model: {best_model_name} (ROC-AUC: {best_score:.4f})")
    
    # Save best model and artifacts
    with open(os.path.join(model_path, f'{disease}_model.pkl'), 'wb') as f:
        pickle.dump(best_model, f)
    
    with open(os.path.join(model_path, f'{disease}_scaler.pkl'), 'wb') as f:
        pickle.dump(scaler, f)
    
    with open(os.path.join(model_path, f'{disease}_features.pkl'), 'wb') as f:
        pickle.dump(feature_names, f)
    
    results_summary[disease] = {
        'best_model': best_model_name,
        'roc_auc': best_score,
        'accuracy': disease_results[best_model_name]['accuracy'],
        'precision': disease_results[best_model_name]['precision'],
        'recall': disease_results[best_model_name]['recall'],
        'f1_score': disease_results[best_model_name]['f1_score']
    }

print("\n" + "="*80)
print("SUMMARY - BEST MODELS SELECTED")
print("="*80)

for disease, results in results_summary.items():
    print(f"\n{DISEASE_NAMES[disease].upper()}")
    print(f"  Model:     {results['best_model']}")
    print(f"  Accuracy:  {results['accuracy']:.4f}")
    print(f"  Precision: {results['precision']:.4f}")
    print(f"  Recall:    {results['recall']:.4f}")
    print(f"  F1-Score:  {results['f1_score']:.4f}")
    print(f"  ROC-AUC:   {results['roc_auc']:.4f}")

print("\n✅ All models trained and saved successfully!")
print("="*80 + "\n")
