# System Architecture & Data Flow

## Application Structure

```
                        ┌─────────────────────────────────┐
                        │   Natural Disaster Prediction    │
                        │   System - Home Page (/)         │
                        └──────────┬──────────────────────┘
                                   │
                ┌──────────────────┼──────────────────┐
                │                  │                  │
        ┌───────▼────────┐ ┌──────▼────────┐ ┌──────▼──────────┐
        │  Forest Fire   │ │  Earthquake   │ │  Flood          │
        │  Detection     │ │  Forecasting  │ │  Detection      │
        │  /forest-fire  │ │  /earthquake  │ │  /flood         │
        └───────┬────────┘ └──────┬────────┘ └──────┬──────────┘
                │                  │                  │
                │                  │                  │
        ┌───────▼────────┐ ┌──────▼────────┐ ┌──────▼──────────┐
        │ Input Form     │ │ Input Form    │ │ Input Form      │
        │ - Temp         │ │ - Magnitude   │ │ - Image Upload  │
        │ - Oxygen       │ │ - Depth       │ │ - Vegetation    │
        │ - Humidity     │ │ - NST         │ │ - Water Index   │
        └───────┬────────┘ │ - Gap         │ └──────┬──────────┘
                │          │ - RMS         │        │
                │          └──────┬────────┘        │
                │                 │                  │
        ┌───────▼────────┐ ┌──────▼────────┐ ┌──────▼──────────┐
        │ Prediction API │ │ Prediction API│ │ Prediction API  │
        │ /predict/      │ │ /predict/     │ │ /predict/       │
        │ forest-fire    │ │ earthquake    │ │ flood           │
        └───────┬────────┘ └──────┬────────┘ └──────┬──────────┘
                │                  │                  │
        ┌───────▼────────┐ ┌──────▼────────┐ ┌──────▼──────────┐
        │  Model        │ │  Model       │ │  Model         │
        │  (Logistic    │ │  (Random     │ │  (Logistic     │
        │  Regression)  │ │  Forest)     │ │  Regression)   │
        │  model.pkl    │ │ earthquake_  │ │ flood_         │
        │               │ │ model.pkl    │ │ model.pkl      │
        └───────┬────────┘ └──────┬────────┘ └──────┬──────────┘
                │                  │                  │
        ┌───────▼────────┐ ┌──────▼────────┐ ┌──────▼──────────┐
        │ Probability    │ │ Magnitude     │ │ Probability     │
        │ Score          │ │ (Continuous)  │ │ (Binary Class)  │
        │ (0-1)          │ │ (e.g. 5.2)    │ │ (Flood/No Flood)│
        └───────┬────────┘ └──────┬────────┘ └──────┬──────────┘
                │                  │                  │
                └──────────────────┼──────────────────┘
                                   │
                        ┌──────────▼──────────┐
                        │  Result Display    │
                        │  (HTML Template)   │
                        └────────────────────┘
```

## Data Flow - Forest Fire Example

```
User Input
├─ Temperature: 45°C
├─ Oxygen: 32 ppm
└─ Humidity: 60%
        │
        ▼
Flask App (/predict/forest-fire)
        │
        ├─ Parse form data
        ├─ Convert to numpy array
        └─ [45, 32, 60]
        │
        ▼
Logistic Regression Model
        │
        ├─ Input: [45, 32, 60]
        └─ Output: [prob_no_fire, prob_fire]
        │         [0.3, 0.7]
        │
        ▼
Probability Processing
        │
        ├─ Extract probability[0][1] = 0.7
        ├─ Format to 2 decimals = "0.70"
        └─ Compare with threshold 0.5
        │
        ▼
Decision Logic
        │
        ├─ If prob > 0.5:
        │   └─ "Your Forest is in Danger"
        │       "Probability: 0.70"
        │
        └─ Else:
            └─ "Your Forest is safe"
                "Probability: 0.30"
        │
        ▼
Render Result
        │
        └─ Return forest_fire.html with prediction
```

## Data Flow - Earthquake Example

```
User Input
├─ Magnitude: 5.2
├─ Depth: 15 km
├─ NST: 50
├─ Gap: 120°
└─ RMS: 0.45
        │
        ▼
Flask App (/predict/earthquake)
        │
        ├─ Parse form data
        ├─ Convert to numpy array
        └─ [5.2, 15, 50, 120, 0.45]
        │
        ▼
Feature Scaling (StandardScaler)
        │
        └─ Transform features to normalized values
        │
        ▼
Random Forest Regressor Model
        │
        ├─ Input: [scaled_features]
        └─ Output: Predicted magnitude (continuous)
        │         Example: 5.8
        │
        ▼
Probability Processing
        │
        ├─ Format result = "5.80"
        └─ Evaluate magnitude level
        │
        ▼
Decision Logic
        │
        ├─ If magnitude > 5.0:
        │   └─ "WARNING: High magnitude earthquake"
        │
        └─ Else:
            └─ "Predicted magnitude: X.XX"
        │
        ▼
Render Result
        │
        └─ Return earthquake.html with prediction
```

## Data Flow - Flood Example

```
User Input
├─ Image Upload
├─ Vegetation Index: 0.65
└─ Water Index: 0.42
        │
        ▼
Flask App (/predict/flood)
        │
        ├─ Parse form data
        ├─ Process image (if provided)
        └─ Extract features
        │   [rainfall, river_level, soil_moisture, urban_index]
        │
        ▼
Logistic Regression Model
        │
        ├─ Input: [features]
        └─ Output: [prob_no_flood, prob_flood]
        │         [0.35, 0.65]
        │
        ▼
Probability Processing
        │
        ├─ Extract probability[0][1] = 0.65
        ├─ Format to 2 decimals = "0.65"
        └─ Threshold = 0.5
        │
        ▼
Decision Logic
        │
        ├─ If prob > 0.5:
        │   └─ "WARNING: High probability of flooding"
        │       "Probability: 0.65"
        │
        └─ Else:
            └─ "Low probability of flooding"
                "Probability: 0.XX"
        │
        ▼
Render Result
        │
        └─ Return flood.html with prediction
```

## Model Training Pipeline

```
Raw Data → Data Cleaning → Feature Selection → Preprocessing → Model Training → Model Evaluation → Save Model

Forest Fire:
  Forest_fire.csv → Remove NaN → [Temp, O2, Humidity] → No scaling needed → Logistic Regression → Accuracy → model.pkl

Earthquake:
  Earthquake_dataset.csv → Remove NaN → [Depth, NST, Gap, RMS] → StandardScaler → Random Forest → R² Score → earthquake_model.pkl

Flood:
  Synthetic Data → Normalize → [Rainfall, River_Level, Soil_Moisture, Urban_Index] → No scaling needed → Logistic Regression → Accuracy → flood_model.pkl
```

## File Dependencies

```
app.py (Main Application)
├── Imports: flask, pickle, numpy
├── Loads Models:
│   ├── model.pkl (Forest Fire)
│   ├── earthquake_model.pkl (Earthquake)
│   └── flood_model.pkl (Flood)
└── Renders Templates:
    ├── index.html
    ├── forest_fire.html
    ├── earthquake.html
    └── flood.html

train_earthquake_model.py
├── Reads: Earthquake_dataset.csv
├── Uses: pandas, sklearn, pickle
└── Creates: earthquake_model.pkl

train_flood_model.py
├── Uses: numpy, sklearn, pickle
├── Generates: Synthetic data
└── Creates: flood_model.pkl

forest_fire.py
├── Reads: Forest_fire.csv
├── Uses: pandas, sklearn, pickle
└── Creates: model.pkl
```

## Technology Stack

```
Frontend:
├── HTML5
├── CSS3 (Materialize Framework)
└── JavaScript (jQuery, Materialize.js)

Backend:
├── Python 3.x
├── Flask (Web Framework)
├── scikit-learn (Machine Learning)
├── numpy (Numerical Computing)
└── pandas (Data Processing)

Machine Learning:
├── Logistic Regression (Forest Fire, Flood)
├── Random Forest (Earthquake)
└── StandardScaler (Feature Normalization)

Data Storage:
├── CSV Files (Raw Data)
└── Pickle Files (Trained Models)
```

## Deployment Architecture

```
Local Development:
  user browser (localhost:5000)
        │
        ▼
  Flask Development Server
        │
        ├─ Route handling
        ├─ Template rendering
        └─ Model prediction
        │
        ▼
  Trained Models (PKL files)
```

For Production:
```
User ──► Web Server (Nginx/Apache) ──► WSGI App Server (Gunicorn) ──► Flask App ──► Models
                                                                        │
                                                                    Database
```

## Database Schema (Future Implementation)

```
predictions table:
├─ id (PRIMARY KEY)
├─ disaster_type (VARCHAR: forest_fire, earthquake, flood)
├─ input_data (JSON)
├─ prediction_result (FLOAT)
├─ confidence (FLOAT)
├─ timestamp (DATETIME)
└─ user_id (FOREIGN KEY)

users table:
├─ id (PRIMARY KEY)
├─ username (VARCHAR)
├─ email (VARCHAR)
├─ password_hash (VARCHAR)
└─ created_at (DATETIME)
```

---

**Note**: This is a comprehensive overview of the system architecture. For specific implementation details, refer to the code files and documentation.
