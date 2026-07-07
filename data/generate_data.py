import pandas as pd
import numpy as np
import os

np.random.seed(42)

# ===========================
# HEART DISEASE DATASET
# ===========================
print("Generating Heart Disease Dataset...")
n_samples = 1000

heart_disease_data = {
    'age': np.random.randint(29, 77, n_samples),
    'sex': np.random.choice([0, 1], n_samples),  # 0=Female, 1=Male
    'cp': np.random.choice([0, 1, 2, 3], n_samples),  # Chest pain type
    'trestbps': np.random.randint(90, 200, n_samples),  # Resting BP
    'chol': np.random.randint(126, 564, n_samples),  # Cholesterol
    'fbs': np.random.choice([0, 1], n_samples),  # Fasting blood sugar > 120
    'restecg': np.random.choice([0, 1, 2], n_samples),  # Resting ECG
    'thalach': np.random.randint(60, 202, n_samples),  # Max heart rate
    'exang': np.random.choice([0, 1], n_samples),  # Exercise induced angina
    'oldpeak': np.random.uniform(0, 6.2, n_samples),  # ST depression
    'slope': np.random.choice([0, 1, 2], n_samples),  # ST slope
    'ca': np.random.choice([0, 1, 2, 3, 4], n_samples),  # Vessels
    'thal': np.random.choice([0, 1, 2, 3], n_samples),  # Thalassemia
}

df_heart = pd.DataFrame(heart_disease_data)

# Create target variable (Heart disease presence)
df_heart['heart_disease'] = (
    (df_heart['age'] > 50) * 0.3 +
    (df_heart['chol'] > 240) * 0.2 +
    (df_heart['trestbps'] > 140) * 0.2 +
    (df_heart['thalach'] < 100) * 0.15 +
    (df_heart['oldpeak'] > 2) * 0.15
) > 0.5
df_heart['heart_disease'] = df_heart['heart_disease'].astype(int)

output_dir = os.path.dirname(__file__)
df_heart.to_csv(os.path.join(output_dir, 'heart_disease.csv'), index=False)
print(f"✓ Heart Disease Dataset: {len(df_heart)} samples")
print(f"  Disease: {df_heart['heart_disease'].sum()} cases, Healthy: {len(df_heart) - df_heart['heart_disease'].sum()} cases\n")

# ===========================
# DIABETES DATASET
# ===========================
print("Generating Diabetes Dataset...")
diabetes_data = {
    'pregnancies': np.random.randint(0, 17, n_samples),
    'glucose': np.random.randint(44, 199, n_samples),  # Blood glucose
    'blood_pressure': np.random.randint(24, 122, n_samples),
    'skin_thickness': np.random.randint(7, 99, n_samples),
    'insulin': np.random.randint(14, 846, n_samples),
    'bmi': np.random.uniform(18.2, 67.1, n_samples),  # Body Mass Index
    'diabetes_pedigree': np.random.uniform(0.078, 2.42, n_samples),
    'age': np.random.randint(21, 81, n_samples),
}

df_diabetes = pd.DataFrame(diabetes_data)

# Create target variable (Diabetes presence)
df_diabetes['diabetes'] = (
    (df_diabetes['glucose'] > 126) * 0.4 +
    (df_diabetes['bmi'] > 30) * 0.3 +
    (df_diabetes['age'] > 50) * 0.15 +
    (df_diabetes['insulin'] > 120) * 0.15
) > 0.5
df_diabetes['diabetes'] = df_diabetes['diabetes'].astype(int)

df_diabetes.to_csv(os.path.join(output_dir, 'diabetes.csv'), index=False)
print(f"✓ Diabetes Dataset: {len(df_diabetes)} samples")
print(f"  Diabetic: {df_diabetes['diabetes'].sum()} cases, Non-Diabetic: {len(df_diabetes) - df_diabetes['diabetes'].sum()} cases\n")

# ===========================
# BREAST CANCER DATASET
# ===========================
print("Generating Breast Cancer Dataset...")
breast_cancer_data = {
    'mean_radius': np.random.uniform(6.98, 28.11, n_samples),
    'mean_texture': np.random.uniform(9.71, 39.28, n_samples),
    'mean_perimeter': np.random.uniform(43.79, 188.5, n_samples),
    'mean_area': np.random.uniform(143.5, 2501, n_samples),
    'mean_smoothness': np.random.uniform(0.053, 0.163, n_samples),
    'mean_compactness': np.random.uniform(0.019, 0.345, n_samples),
    'mean_concavity': np.random.uniform(0, 0.427, n_samples),
    'mean_concave_points': np.random.uniform(0, 0.201, n_samples),
    'mean_symmetry': np.random.uniform(0.106, 0.304, n_samples),
    'mean_fractal_dimension': np.random.uniform(0.05, 0.097, n_samples),
    'radius_error': np.random.uniform(0.112, 2.873, n_samples),
    'texture_error': np.random.uniform(0.36, 4.885, n_samples),
    'perimeter_error': np.random.uniform(0.757, 21.98, n_samples),
    'area_error': np.random.uniform(6.802, 542.2, n_samples),
    'smoothness_error': np.random.uniform(0.002, 0.031, n_samples),
    'compactness_error': np.random.uniform(0.002, 0.135, n_samples),
    'concavity_error': np.random.uniform(0, 0.396, n_samples),
    'concave_points_error': np.random.uniform(0, 0.053, n_samples),
    'symmetry_error': np.random.uniform(0.008, 0.079, n_samples),
    'fractal_dimension_error': np.random.uniform(0.001, 0.03, n_samples),
    'worst_radius': np.random.uniform(7.93, 36.04, n_samples),
    'worst_texture': np.random.uniform(12.02, 49.54, n_samples),
    'worst_perimeter': np.random.uniform(50.41, 251.2, n_samples),
    'worst_area': np.random.uniform(185.2, 4254, n_samples),
    'worst_smoothness': np.random.uniform(0.071, 0.223, n_samples),
    'worst_compactness': np.random.uniform(0.027, 1.058, n_samples),
    'worst_concavity': np.random.uniform(0, 1.252, n_samples),
    'worst_concave_points': np.random.uniform(0, 0.291, n_samples),
    'worst_symmetry': np.random.uniform(0.156, 0.664, n_samples),
    'worst_fractal_dimension': np.random.uniform(0.055, 0.208, n_samples),
}

df_cancer = pd.DataFrame(breast_cancer_data)

# Create target variable (Cancer presence)
df_cancer['cancer'] = (
    (df_cancer['mean_radius'] > 17) * 0.3 +
    (df_cancer['mean_concavity'] > 0.1) * 0.25 +
    (df_cancer['worst_concavity'] > 0.5) * 0.25 +
    (df_cancer['mean_compactness'] > 0.1) * 0.2
) > 0.5
df_cancer['cancer'] = df_cancer['cancer'].astype(int)

df_cancer.to_csv(os.path.join(output_dir, 'breast_cancer.csv'), index=False)
print(f"✓ Breast Cancer Dataset: {len(df_cancer)} samples")
print(f"  Malignant: {df_cancer['cancer'].sum()} cases, Benign: {len(df_cancer) - df_cancer['cancer'].sum()} cases\n")

print("✅ All datasets generated successfully!")
