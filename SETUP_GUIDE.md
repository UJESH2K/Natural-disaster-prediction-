# Setup and Usage Guide - Multi-Disaster Prediction System

## Overview
This application has been refactored to support prediction for **three types of natural disasters**:
1. **Forest Fire Detection** - Predicts probability of forest fire based on environmental conditions
2. **Earthquake Forecasting** - Predicts earthquake magnitude based on seismic data
3. **Flood Detection** - Detects flooding probability based on environmental factors

## Requirements
```
Flask
scikit-learn
numpy
pandas
TensorFlow/Keras (for flood detection with images)
```

## Installation & Setup

### Step 1: Install Dependencies
```bash
python -m pip install flask scikit-learn numpy pandas tensorflow keras
```

### Step 2: Train the Models

#### Forest Fire Model
The forest fire model is already trained and saved as `model.pkl` from the existing code.

#### Earthquake Model
Train the earthquake forecasting model using:
```bash
python train_earthquake_model.py
```
This will create `earthquake_model.pkl` using the Earthquake_dataset.csv file.

#### Flood Detection Model
Train the flood detection model using:
```bash
python train_flood_model.py
```
This will create `flood_model.pkl` with a synthetic dataset for demonstration.

**Note**: For production use, replace the synthetic data in `train_flood_model.py` with your actual flood detection data.

### Step 3: Run the Application
```bash
python app.py
```

Or use Flask directly:
```bash
python -m flask run
```

The application will run on `http://127.0.0.1:5000/`

## File Structure

```
app.py                          # Main Flask application
train_earthquake_model.py       # Script to train earthquake model
train_flood_model.py            # Script to train flood detection model

templates/
├── index.html                 # Home page with disaster selection
├── forest_fire.html           # Forest fire prediction interface
├── earthquake.html            # Earthquake forecasting interface
└── flood.html                 # Flood detection interface

static/
├── css/
│   ├── materialize.css        # Materialize framework
│   ├── materialize.min.css
│   └── style.css              # Custom styles
└── js/
    ├── materialize.js         # Materialize JS
    ├── materialize.min.js
    └── init.js                # Initialization script

Data/
├── Forest_fire.csv            # Forest fire dataset
├── Earthquake_dataset.csv     # Earthquake dataset (14,698 records)
```

## Application Routes

### Home Page
- **URL**: `/` 
- **Description**: Landing page with selection of all three disaster types

### Forest Fire Prediction
- **Route**: `/forest-fire`
- **Predict URL**: `/predict/forest-fire` (POST)
- **Input Parameters**:
  - Temperature (Celsius)
  - Oxygen (ppm)
  - Humidity (%)
- **Output**: Probability of fire occurrence (0-1)
- **Model**: Logistic Regression

### Earthquake Forecasting
- **Route**: `/earthquake`
- **Predict URL**: `/predict/earthquake` (POST)
- **Input Parameters**:
  - Magnitude (numeric)
  - Depth (km)
  - NST - Number of Stations
  - Gap (degrees) - Azimuthal gap
  - RMS - Root Mean Square travel time residuals
- **Output**: Predicted earthquake magnitude
- **Model**: Random Forest Regressor

### Flood Detection
- **Route**: `/flood`
- **Predict URL**: `/predict/flood` (POST)
- **Input Parameters**:
  - Image (file upload)
  - Vegetation Index (0-1)
  - Water Index (-1 to 1)
- **Output**: Flood probability classification
- **Model**: Logistic Regression (can be upgraded to CNN)

## Model Information

### Forest Fire Model
- **Algorithm**: Logistic Regression
- **Features**: Temperature, Oxygen, Humidity
- **Training Data**: Forest_fire.csv
- **Output**: Binary classification (0 or 1)

### Earthquake Model
- **Algorithm**: Random Forest Regressor
- **Features**: Depth, Number of Stations (NST), Azimuthal Gap, RMS
- **Training Data**: Earthquake_dataset.csv (14,698 seismic records)
- **Region**: Hindu Kush Mountain region
- **Output**: Continuous value (earthquake magnitude)

### Flood Model
- **Algorithm**: Logistic Regression
- **Features**: Rainfall, River Level, Soil Moisture, Urban Development Index
- **Training Data**: Synthetic (can be replaced with real data)
- **Output**: Binary classification (Flood/No Flood)

## How It Works

1. **Home Page**: User selects which disaster type to predict
2. **Prediction Page**: User enters relevant parameters for the selected disaster
3. **Model Processing**: Flask sends data to the trained model for prediction
4. **Results**: System displays the prediction result with interpretation

## Customization

### Training Your Own Models
Edit the training scripts (`train_earthquake_model.py`, `train_flood_model.py`) to:
- Use your own datasets
- Adjust model parameters
- Add feature engineering
- Implement different algorithms

### Extending the System
To add a new disaster type:
1. Create a training script (`train_new_disaster_model.py`)
2. Create an HTML template (`templates/new_disaster.html`)
3. Add routes in `app.py`:
   - GET route for the prediction page
   - POST route for predictions
4. Add link to home page (`templates/index.html`)

## Troubleshooting

### Model Not Found Error
- Ensure you've run the training scripts: `python train_earthquake_model.py` and `python train_flood_model.py`
- Check that the model pickle files exist in the project root

### Import Errors
- Verify all dependencies are installed: `pip install -r requirements.txt`
- Use a virtual environment: `python -m venv venv` then activate it

### Port Already in Use
- Change the port in `app.py`: `app.run(debug=True, port=5001)`

## Future Enhancements

1. **Deep Learning for Images**: Implement MobileNet CNN for actual flood image detection
2. **Real-time Data Integration**: Connect to live seismic and weather data APIs
3. **Database Integration**: Store predictions and train on historical data
4. **Multi-language Support**: Add internationalization (i18n)
5. **Mobile App**: Create mobile version for disaster response
6. **Advanced Analytics**: Add data visualization and trend analysis

## Contributing
To improve this system, you can:
- Train models with better datasets
- Implement more sophisticated algorithms
- Add additional disaster types
- Improve the user interface
- Add API endpoints for integration with other systems

## License
This project is for educational purposes in natural disaster prediction.
