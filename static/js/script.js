// Disease feature configurations
const diseaseFeatures = {
    'heart_disease': {
        'name': 'Heart Disease',
        'fields': [
            { name: 'age', label: 'Age', type: 'number', min: 29, max: 77, placeholder: 'e.g., 45' },
            { name: 'sex', label: 'Sex (0=Female, 1=Male)', type: 'number', min: 0, max: 1, placeholder: '0 or 1' },
            { name: 'cp', label: 'Chest Pain Type (0-3)', type: 'number', min: 0, max: 3, placeholder: '0-3' },
            { name: 'trestbps', label: 'Resting Blood Pressure (mmHg)', type: 'number', min: 90, max: 200, placeholder: 'e.g., 120' },
            { name: 'chol', label: 'Serum Cholesterol (mg/dl)', type: 'number', min: 126, max: 564, placeholder: 'e.g., 240' },
            { name: 'fbs', label: 'Fasting Blood Sugar > 120 (0/1)', type: 'number', min: 0, max: 1, placeholder: '0 or 1' },
            { name: 'restecg', label: 'Resting ECG (0-2)', type: 'number', min: 0, max: 2, placeholder: '0-2' },
            { name: 'thalach', label: 'Max Heart Rate Achieved', type: 'number', min: 60, max: 202, placeholder: 'e.g., 150' },
            { name: 'exang', label: 'Exercise Induced Angina (0/1)', type: 'number', min: 0, max: 1, placeholder: '0 or 1' },
            { name: 'oldpeak', label: 'ST Depression (0-6.2)', type: 'number', min: 0, max: 6.2, step: 0.1, placeholder: 'e.g., 2.5' },
            { name: 'slope', label: 'ST Slope (0-2)', type: 'number', min: 0, max: 2, placeholder: '0-2' },
            { name: 'ca', label: 'Number of Major Vessels (0-4)', type: 'number', min: 0, max: 4, placeholder: '0-4' },
            { name: 'thal', label: 'Thalassemia Type (0-3)', type: 'number', min: 0, max: 3, placeholder: '0-3' }
        ]
    },
    'diabetes': {
        'name': 'Diabetes',
        'fields': [
            { name: 'pregnancies', label: 'Number of Pregnancies', type: 'number', min: 0, max: 17, placeholder: 'e.g., 3' },
            { name: 'glucose', label: 'Fasting Blood Glucose (mg/dl)', type: 'number', min: 44, max: 199, placeholder: 'e.g., 120' },
            { name: 'blood_pressure', label: 'Blood Pressure (mmHg)', type: 'number', min: 24, max: 122, placeholder: 'e.g., 70' },
            { name: 'skin_thickness', label: 'Skin Thickness (mm)', type: 'number', min: 7, max: 99, placeholder: 'e.g., 25' },
            { name: 'insulin', label: 'Insulin Level (mu U/ml)', type: 'number', min: 14, max: 846, placeholder: 'e.g., 100' },
            { name: 'bmi', label: 'Body Mass Index', type: 'number', min: 18.2, max: 67.1, step: 0.1, placeholder: 'e.g., 25.5' },
            { name: 'diabetes_pedigree', label: 'Diabetes Pedigree Function', type: 'number', min: 0.078, max: 2.42, step: 0.01, placeholder: 'e.g., 0.5' },
            { name: 'age', label: 'Age (Years)', type: 'number', min: 21, max: 81, placeholder: 'e.g., 45' }
        ]
    },
    'cancer': {
        'name': 'Breast Cancer',
        'fields': [
            { name: 'mean_radius', label: 'Mean Radius', type: 'number', min: 6.98, max: 28.11, step: 0.1, placeholder: 'e.g., 15' },
            { name: 'mean_texture', label: 'Mean Texture', type: 'number', min: 9.71, max: 39.28, step: 0.1, placeholder: 'e.g., 20' },
            { name: 'mean_perimeter', label: 'Mean Perimeter', type: 'number', min: 43.79, max: 188.5, step: 0.1, placeholder: 'e.g., 100' },
            { name: 'mean_area', label: 'Mean Area', type: 'number', min: 143.5, max: 2501, step: 1, placeholder: 'e.g., 500' },
            { name: 'mean_smoothness', label: 'Mean Smoothness', type: 'number', min: 0.053, max: 0.163, step: 0.001, placeholder: 'e.g., 0.1' },
            { name: 'mean_compactness', label: 'Mean Compactness', type: 'number', min: 0.019, max: 0.345, step: 0.01, placeholder: 'e.g., 0.15' },
            { name: 'mean_concavity', label: 'Mean Concavity', type: 'number', min: 0, max: 0.427, step: 0.01, placeholder: 'e.g., 0.1' },
            { name: 'mean_concave_points', label: 'Mean Concave Points', type: 'number', min: 0, max: 0.201, step: 0.01, placeholder: 'e.g., 0.05' },
            { name: 'mean_symmetry', label: 'Mean Symmetry', type: 'number', min: 0.106, max: 0.304, step: 0.01, placeholder: 'e.g., 0.2' },
            { name: 'mean_fractal_dimension', label: 'Mean Fractal Dimension', type: 'number', min: 0.05, max: 0.097, step: 0.001, placeholder: 'e.g., 0.07' },
            { name: 'radius_error', label: 'Radius Error', type: 'number', min: 0.112, max: 2.873, step: 0.1, placeholder: 'e.g., 0.5' },
            { name: 'texture_error', label: 'Texture Error', type: 'number', min: 0.36, max: 4.885, step: 0.1, placeholder: 'e.g., 1.5' },
            { name: 'perimeter_error', label: 'Perimeter Error', type: 'number', min: 0.757, max: 21.98, step: 0.5, placeholder: 'e.g., 5' },
            { name: 'area_error', label: 'Area Error', type: 'number', min: 6.802, max: 542.2, step: 1, placeholder: 'e.g., 50' },
            { name: 'smoothness_error', label: 'Smoothness Error', type: 'number', min: 0.002, max: 0.031, step: 0.001, placeholder: 'e.g., 0.01' },
            { name: 'compactness_error', label: 'Compactness Error', type: 'number', min: 0.002, max: 0.135, step: 0.01, placeholder: 'e.g., 0.05' },
            { name: 'concavity_error', label: 'Concavity Error', type: 'number', min: 0, max: 0.396, step: 0.01, placeholder: 'e.g., 0.1' },
            { name: 'concave_points_error', label: 'Concave Points Error', type: 'number', min: 0, max: 0.053, step: 0.01, placeholder: 'e.g., 0.02' },
            { name: 'symmetry_error', label: 'Symmetry Error', type: 'number', min: 0.008, max: 0.079, step: 0.001, placeholder: 'e.g., 0.03' },
            { name: 'fractal_dimension_error', label: 'Fractal Dimension Error', type: 'number', min: 0.001, max: 0.03, step: 0.001, placeholder: 'e.g., 0.01' },
            { name: 'worst_radius', label: 'Worst Radius', type: 'number', min: 7.93, max: 36.04, step: 0.1, placeholder: 'e.g., 20' },
            { name: 'worst_texture', label: 'Worst Texture', type: 'number', min: 12.02, max: 49.54, step: 0.1, placeholder: 'e.g., 30' },
            { name: 'worst_perimeter', label: 'Worst Perimeter', type: 'number', min: 50.41, max: 251.2, step: 1, placeholder: 'e.g., 150' },
            { name: 'worst_area', label: 'Worst Area', type: 'number', min: 185.2, max: 4254, step: 1, placeholder: 'e.g., 1000' },
            { name: 'worst_smoothness', label: 'Worst Smoothness', type: 'number', min: 0.071, max: 0.223, step: 0.01, placeholder: 'e.g., 0.15' },
            { name: 'worst_compactness', label: 'Worst Compactness', type: 'number', min: 0.027, max: 1.058, step: 0.01, placeholder: 'e.g., 0.5' },
            { name: 'worst_concavity', label: 'Worst Concavity', type: 'number', min: 0, max: 1.252, step: 0.01, placeholder: 'e.g., 0.5' },
            { name: 'worst_concave_points', label: 'Worst Concave Points', type: 'number', min: 0, max: 0.291, step: 0.01, placeholder: 'e.g., 0.1' },
            { name: 'worst_symmetry', label: 'Worst Symmetry', type: 'number', min: 0.156, max: 0.664, step: 0.01, placeholder: 'e.g., 0.3' },
            { name: 'worst_fractal_dimension', label: 'Worst Fractal Dimension', type: 'number', min: 0.055, max: 0.208, step: 0.01, placeholder: 'e.g., 0.1' }
        ]
    }
};

// Modal handling
const modal = document.getElementById('predictionModal');
const closeBtn = document.querySelector('.close');

if (closeBtn) {
    closeBtn.onclick = () => {
        modal.style.display = 'none';
    };
}

window.onclick = (event) => {
    if (event.target === modal) {
        modal.style.display = 'none';
    }
};

// Disease card click handlers
document.querySelectorAll('.disease-card').forEach(card => {
    const selectBtn = card.querySelector('.select-btn');
    if (selectBtn) {
        selectBtn.addEventListener('click', () => {
            const disease = card.getAttribute('data-disease');
            openDiseaseForm(disease);
        });
    }
});

// Open disease form in modal
function openDiseaseForm(disease) {
    const diseaseConfig = diseaseFeatures[disease];
    const modalTitle = document.getElementById('modalTitle');
    const modalBody = document.getElementById('modalBody');
    
    modalTitle.textContent = diseaseConfig.name + ' Risk Assessment';
    
    // Build form HTML
    let formHTML = '<form id="diseaseForm">';
    formHTML += '<div class="form-grid">';
    
    diseaseConfig.fields.forEach(field => {
        formHTML += `
            <div class="form-group">
                <label for="${field.name}">${field.label}</label>
                <input 
                    type="${field.type}" 
                    id="${field.name}" 
                    name="${field.name}" 
                    min="${field.min}" 
                    max="${field.max}"
                    ${field.step ? `step="${field.step}"` : ''}
                    placeholder="${field.placeholder}"
                    required
                />
                <small>Range: ${field.min} - ${field.max}</small>
            </div>
        `;
    });
    
    formHTML += '</div>';
    formHTML += `
        <div style="display: flex; gap: 1rem; margin-top: 2rem;">
            <button type="submit" class="btn-predict">
                <i class="fas fa-heartbeat"></i> Predict Risk
            </button>
            <button type="reset" class="btn-reset">
                <i class="fas fa-redo"></i> Clear
            </button>
        </div>
    `;
    formHTML += '</form>';
    formHTML += '<div id="resultContainer"></div>';
    
    modalBody.innerHTML = formHTML;
    modal.style.display = 'block';
    
    // Add form submission handler
    document.getElementById('diseaseForm').addEventListener('submit', (e) => {
        e.preventDefault();
        submitPrediction(disease);
    });
}

// Submit prediction
async function submitPrediction(disease) {
    const form = document.getElementById('diseaseForm');
    const resultContainer = document.getElementById('resultContainer');
    
    // Show loading
    resultContainer.innerHTML = `
        <div class="loading-spinner">
            <div class="spinner"></div>
            <p>Analyzing medical data...</p>
        </div>
    `;
    
    try {
        // Gather form data
        const formData = new FormData(form);
        const data = { disease };
        
        for (let [key, value] of formData.entries()) {
            data[key] = value;
        }
        
        // Send to backend
        const response = await fetch('/predict', {
            method: 'POST',
            headers: {
                'Content-Type': 'application/json',
            },
            body: JSON.stringify(data)
        });
        
        if (!response.ok) {
            const error = await response.json();
            throw new Error(error.error || 'Prediction failed');
        }
        
        const result = await response.json();
        displayResults(result);
        
    } catch (error) {
        resultContainer.innerHTML = `
            <div class="error-message">
                <i class="fas fa-exclamation-circle"></i> Error: ${error.message}
            </div>
        `;
    }
}

// Display results
function displayResults(result) {
    const resultContainer = document.getElementById('resultContainer');
    
    const riskColor = result.risk_color;
    const resultHTML = `
        <div style="margin-top: 2rem;">
            <div class="result-card" style="background: linear-gradient(135deg, ${riskColor} 0%, ${riskColor}dd 100%);">
                <h3>${result.prediction}</h3>
                <p style="font-size: 1rem; margin-top: 0.5rem;">${result.disease_name} Risk Assessment</p>
            </div>
            
            <div class="results-grid">
                <div class="result-box">
                    <div class="result-label">Risk Score</div>
                    <div class="result-value">${result.risk_score}/100</div>
                </div>
                <div class="result-box">
                    <div class="result-label">Risk Level</div>
                    <div class="result-value" style="color: ${riskColor}; font-size: 1.2rem;">${result.risk_level}</div>
                </div>
                <div class="result-box">
                    <div class="result-label">Confidence</div>
                    <div class="result-value">${result.confidence}%</div>
                </div>
            </div>
            
            <div class="probability-section">
                <h3>Prediction Probability</h3>
                <div class="probability-bars">
                    <div class="probability-item">
                        <div style="margin-bottom: 0.5rem; font-weight: 600;">${result.positive_label}</div>
                        <div class="probability-bar">
                            <div class="probability-fill positive" style="width: ${result.probability_positive}%"></div>
                        </div>
                        <div class="probability-text">${result.probability_positive}%</div>
                    </div>
                    <div class="probability-item">
                        <div style="margin-bottom: 0.5rem; font-weight: 600;">${result.negative_label}</div>
                        <div class="probability-bar">
                            <div class="probability-fill negative" style="width: ${result.probability_negative}%"></div>
                        </div>
                        <div class="probability-text">${result.probability_negative}%</div>
                    </div>
                </div>
            </div>
            
            <div class="disclaimer" style="margin-top: 2rem;">
                <i class="fas fa-info-circle"></i> <strong>Disclaimer:</strong> This assessment is for informational purposes only and should not replace professional medical advice. Always consult with qualified healthcare professionals for medical concerns.
            </div>
        </div>
    `;
    
    resultContainer.innerHTML = resultHTML;
    resultContainer.scrollIntoView({ behavior: 'smooth', block: 'start' });
}
