import numpy as np
import pandas as pd
from sklearn.preprocessing import StandardScaler
from sklearn.model_selection import train_test_split
from sklearn.ensemble import RandomForestRegressor
from sklearn.metrics import mean_squared_error, r2_score
import pickle
import warnings

warnings.filterwarnings("ignore")

# Load the earthquake dataset
print("Loading earthquake dataset...")
data = pd.read_csv("Earthquake_dataset.csv")

# Display basic info
print(f"Dataset shape: {data.shape}")
print(f"Columns: {data.columns.tolist()}")

# Select relevant features as mentioned in README
# Features: mag, place, depth, nst, gap, rms
# Target: mag (magnitude)

# Prepare features (excluding magnitude which is our target)
features = ['depth', 'nst', 'gap', 'rms']

# Handle missing values
print("\nHandling missing values...")
data_clean = data[['mag'] + features].dropna()
print(f"Dataset shape after removing NaN: {data_clean.shape}")

# Separate features and target
X = data_clean[features].values
y = data_clean['mag'].values

print(f"Features shape: {X.shape}")
print(f"Target shape: {y.shape}")

# Split the data
print("\nSplitting data into train and test sets...")
X_train, X_test, y_train, y_test = train_test_split(X, y, test_size=0.2, random_state=42)

# Scale the features
print("Scaling features...")
scaler = StandardScaler()
X_train_scaled = scaler.fit_transform(X_train)
X_test_scaled = scaler.transform(X_test)

# Train the model
print("\nTraining Random Forest Regressor...")
model = RandomForestRegressor(n_estimators=100, random_state=42, n_jobs=-1)
model.fit(X_train_scaled, y_train)

# Evaluate the model
print("\nEvaluating model...")
y_pred_train = model.predict(X_train_scaled)
y_pred_test = model.predict(X_test_scaled)

train_mse = mean_squared_error(y_train, y_pred_train)
test_mse = mean_squared_error(y_test, y_pred_test)
train_r2 = r2_score(y_train, y_pred_train)
test_r2 = r2_score(y_test, y_pred_test)

print(f"Train MSE: {train_mse:.4f}")
print(f"Test MSE: {test_mse:.4f}")
print(f"Train R² Score: {train_r2:.4f}")
print(f"Test R² Score: {test_r2:.4f}")

# Feature importance
print("\nFeature Importance:")
for feature, importance in zip(features, model.feature_importances_):
    print(f"{feature}: {importance:.4f}")

# Save the model and scaler
print("\nSaving model and scaler...")
pickle.dump(model, open('earthquake_model.pkl', 'wb'))
pickle.dump(scaler, open('earthquake_scaler.pkl', 'wb'))

print("Earthquake model trained and saved successfully!")
print("Files created: earthquake_model.pkl, earthquake_scaler.pkl")
