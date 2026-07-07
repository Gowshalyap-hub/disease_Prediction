from flask import Flask, render_template, request, jsonify
import pickle
import numpy as np
import os

app = Flask(__name__)

MODEL_PATH = os.path.join(os.path.dirname(__file__), 'models')

# Disease configurations
DISEASES = {
    'heart_disease': {
        'name': 'Heart Disease',
        'description': 'Cardiovascular disease prediction',
        'positive_label': 'Disease Detected',
        'negative_label': 'No Disease',
        'risk_color_positive': '#e74c3c',
        'risk_color_negative': '#27ae60'
    },
    'diabetes': {
        'name': 'Diabetes',
        'description': 'Type 2 Diabetes prediction',
        'positive_label': 'Diabetic',
        'negative_label': 'Non-Diabetic',
        'risk_color_positive': '#e67e22',
        'risk_color_negative': '#27ae60'
    },
    'cancer': {
        'name': 'Breast Cancer',
        'description': 'Breast cancer malignancy prediction',
        'positive_label': 'Malignant (High Risk)',
        'negative_label': 'Benign (Low Risk)',
        'risk_color_positive': '#c0392b',
        'risk_color_negative': '#27ae60'
    }
}

# Load models and scalers
models = {}
scalers = {}
features = {}

for disease in DISEASES.keys():
    try:
        with open(os.path.join(MODEL_PATH, f'{disease}_model.pkl'), 'rb') as f:
            models[disease] = pickle.load(f)
        with open(os.path.join(MODEL_PATH, f'{disease}_scaler.pkl'), 'rb') as f:
            scalers[disease] = pickle.load(f)
        with open(os.path.join(MODEL_PATH, f'{disease}_features.pkl'), 'rb') as f:
            features[disease] = pickle.load(f)
    except FileNotFoundError:
        print(f"⚠ Warning: Model files for {disease} not found")

@app.route('/')
def home():
    return render_template('index.html', diseases=DISEASES)

@app.route('/predict', methods=['POST'])
def predict():
    try:
        data = request.get_json()
        disease = data.get('disease')
        
        if disease not in DISEASES:
            return jsonify({'error': 'Invalid disease selected'}), 400
        
        if disease not in models:
            return jsonify({'error': f'Model for {disease} not available'}), 500
        
        # Get disease config
        disease_config = DISEASES[disease]
        model = models[disease]
        scaler = scalers[disease]
        feature_list = features[disease]
        
        # Validate and prepare features
        input_data = {}
        for feature in feature_list:
            if feature not in data or data[feature] == '':
                return jsonify({'error': f'Missing feature: {feature}'}), 400
            
            try:
                input_data[feature] = float(data[feature])
            except ValueError:
                return jsonify({'error': f'Invalid value for {feature}'}), 400
        
        # Create feature vector
        feature_vector = np.array([input_data[f] for f in feature_list]).reshape(1, -1)
        
        # Scale features
        feature_scaled = scaler.transform(feature_vector)
        
        # Make prediction
        prediction = model.predict(feature_scaled)[0]
        probability = model.predict_proba(feature_scaled)[0]
        
        # Calculate risk score (0-100)
        risk_score = probability[1] * 100
        
        # Determine risk level
        if risk_score >= 75:
            risk_level = 'Very High Risk'
            risk_color = '#c0392b'  # Dark Red
        elif risk_score >= 50:
            risk_level = 'High Risk'
            risk_color = '#e74c3c'  # Red
        elif risk_score >= 25:
            risk_level = 'Moderate Risk'
            risk_color = '#f39c12'  # Orange
        else:
            risk_level = 'Low Risk'
            risk_color = '#27ae60'  # Green
        
        result = {
            'disease': disease,
            'disease_name': disease_config['name'],
            'risk_score': round(risk_score, 2),
            'risk_level': risk_level,
            'risk_color': risk_color,
            'prediction': disease_config['positive_label'] if prediction == 1 else disease_config['negative_label'],
            'prediction_value': int(prediction),
            'confidence': round(max(probability) * 100, 2),
            'probability_positive': round(probability[1] * 100, 2),
            'probability_negative': round(probability[0] * 100, 2),
            'positive_label': disease_config['positive_label'],
            'negative_label': disease_config['negative_label'],
            'risk_color_positive': disease_config['risk_color_positive'],
            'risk_color_negative': disease_config['risk_color_negative']
        }
        
        return jsonify(result)
    
    except Exception as e:
        return jsonify({'error': f'Prediction error: {str(e)}'}), 500

@app.route('/disease-info/<disease>')
def disease_info(disease):
    if disease in DISEASES:
        return jsonify(DISEASES[disease])
    return jsonify({'error': 'Disease not found'}), 404

if __name__ == '__main__':
    app.run(debug=True, port=5000)
