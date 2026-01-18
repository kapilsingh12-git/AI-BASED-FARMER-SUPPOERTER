# AI Crop Recommendation System

A web-based application that uses machine learning to provide personalized crop recommendations based on soil properties and environmental conditions.

## Features

- **Easy Input Form**: Simple and intuitive interface for entering soil and environmental data
- **Real-time Predictions**: Get instant crop recommendations based on your inputs
- **Responsive Design**: Works seamlessly on desktop and mobile devices
- **Multiple Soil Types**: Supports various soil types (Alluvial, Black Soil, etc.)
- **Environmental Factors**: Considers temperature, humidity, pH, and rainfall

## Installation

### Prerequisites
- Python 3.7 or higher
- pip (Python package manager)

### Setup Steps

1. **Install Dependencies**
   ```bash
   pip install -r requirements.txt
   ```

2. **Run the Application**
   ```bash
   python app.py
   ```

3. **Access the Web Interface**
   - Open your web browser
   - Navigate to `http://localhost:5000`
   - You should see the crop recommendation form

## Usage

1. **Enter Soil Properties**
   - Nitrogen (N): Amount of nitrogen in mg/kg
   - Phosphorus (P): Amount of phosphorus in mg/kg
   - Potassium (K): Amount of potassium in mg/kg
   - Soil Type: Select from available soil types

2. **Enter Environmental Conditions**
   - Temperature: Average temperature in °C
   - Humidity: Relative humidity as percentage
   - Soil pH: pH level of the soil (0-14 scale)
   - Annual Rainfall: Expected rainfall in mm

3. **Get Recommendation**
   - Click "Get Crop Recommendation" button
   - The system will analyze your data and suggest the best crop

## Project Structure

```
ai based farmer supporter/
├── app.py                 # Flask backend application
├── requirements.txt       # Python dependencies
├── templates/
│   └── index.html        # Main HTML template
└── static/
    ├── style.css         # Stylesheet
    └── script.js         # Frontend JavaScript
```

## Model Details

The system uses a trained machine learning model that considers:
- **Macronutrients**: Nitrogen, Phosphorus, Potassium levels
- **Environmental Factors**: Temperature, humidity, pH, rainfall
- **Soil Type**: Different soil compositions

## API Endpoints

### 1. Get Crop Recommendation
**POST** `/api/predict`

Request Body:
```json
{
  "nitrogen": 90,
  "phosphorus": 42,
  "potassium": 43,
  "temperature": 20.9,
  "humidity": 82.0,
  "ph": 6.5,
  "rainfall": 202.9,
  "soil_type": "Alluvial Soil"
}
```

Response:
```json
{
  "success": true,
  "crop": "rice",
  "message": "Recommended crop: rice"
}
```

### 2. Get Available Soil Types
**GET** `/api/soil-types`

Response:
```json
{
  "success": true,
  "soil_types": ["Alluvial Soil", "Black Soil", "Red Soil", ...]
}
```

## Browser Compatibility

- Chrome 90+
- Firefox 88+
- Safari 14+
- Edge 90+

## Troubleshooting

### Port Already in Use
If port 5000 is already in use, you can change it in `app.py`:
```python
app.run(debug=True, host='0.0.0.0', port=5001)  # Change to different port
```

### Model Files Not Found
Ensure the model files are in the `ml models/` directory:
- `crop_recommendation_models.pkl`
- `crop_encoders.pkl`
- `soil_encoders.pkl`

## Future Enhancements

- [ ] Historical data tracking
- [ ] Crop comparison feature
- [ ] Weather API integration
- [ ] Mobile app version
- [ ] Multi-language support
- [ ] Export recommendations as PDF

## License

This project is provided as-is for educational and agricultural purposes.

## Support

For issues or questions, please check the troubleshooting section or ensure all dependencies are properly installed.
