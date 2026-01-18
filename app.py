from flask import Flask, render_template, request, jsonify
import pickle
import numpy as np
import os
import warnings

warnings.filterwarnings('ignore')

app = Flask(__name__)

# Load models and encoders with error handling
model_path = os.path.join(os.path.dirname(__file__), 'ml models', 'crop_recommendation_models.pkl')
crop_encoders_path = os.path.join(os.path.dirname(__file__), 'ml models', 'crop_encoders.pkl')
soil_encoders_path = os.path.join(os.path.dirname(__file__), 'ml models', 'soil_encoders.pkl')

try:
    with open(model_path, 'rb') as f:
        models = pickle.load(f, encoding='latin1')
except:
    try:
        with open(model_path, 'rb') as f:
            models = pickle.load(f)
    except Exception as e:
        print(f"Warning: Could not load models: {e}")
        models = None

try:
    with open(crop_encoders_path, 'rb') as f:
        crop_encoders = pickle.load(f, encoding='latin1')
except:
    try:
        with open(crop_encoders_path, 'rb') as f:
            crop_encoders = pickle.load(f)
    except Exception as e:
        print(f"Warning: Could not load crop encoders: {e}")
        crop_encoders = None

try:
    with open(soil_encoders_path, 'rb') as f:
        soil_encoders = pickle.load(f, encoding='latin1')
except:
    try:
        with open(soil_encoders_path, 'rb') as f:
            soil_encoders = pickle.load(f)
    except Exception as e:
        print(f"Warning: Could not load soil encoders: {e}")
        soil_encoders = None

@app.route('/')
def index():
    return render_template('index.html')

@app.route('/api/predict', methods=['POST'])
def predict():
    try:
        data = request.json
        
        # Extract input values
        n = float(data.get('nitrogen', 0))
        p = float(data.get('phosphorus', 0))
        k = float(data.get('potassium', 0))
        temperature = float(data.get('temperature', 0))
        humidity = float(data.get('humidity', 0))
        ph = float(data.get('ph', 0))
        rainfall = float(data.get('rainfall', 0))
        soil_type = data.get('soil_type', '')
        
        # Encode soil type
        soil_encoded = soil_encoders.transform([soil_type])[0]
        
        # Prepare features for model
        features = np.array([[n, p, k, temperature, humidity, ph, rainfall, soil_encoded]])
        
        # Get prediction from model
        model = models
        prediction = model.predict(features)[0]
        
        # Decode prediction
        predicted_crop = crop_encoders.inverse_transform([prediction])[0]
        
        return jsonify({
            'success': True,
            'crop': predicted_crop,
            'message': f'Recommended crop: {predicted_crop}'
        })
    
    except Exception as e:
        return jsonify({
            'success': False,
            'error': str(e)
        }), 400

@app.route('/api/soil-types', methods=['GET'])
def get_soil_types():
    try:
        # Get unique soil types from encoder
        soil_types = soil_encoders.classes_.tolist()
        return jsonify({
            'success': True,
            'soil_types': soil_types
        })
    except Exception as e:
        return jsonify({
            'success': False,
            'error': str(e)
        }), 400

if __name__ == '__main__':
    app.run(debug=True, host='0.0.0.0', port=5000)
