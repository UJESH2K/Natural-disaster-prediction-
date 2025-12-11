import numpy as np
from sklearn.linear_model import LogisticRegression
from sklearn.model_selection import train_test_split
import pickle
import warnings

warnings.filterwarnings("ignore")

# Create synthetic flood detection dataset
# Features: Rainfall (mm), River Level (m), Soil Moisture (%), Urban Development Index
# Target: Flood Occurrence (0 = No Flood, 1 = Flood)

print("Creating synthetic flood detection dataset...")

# Synthetic data generation
np.random.seed(42)
n_samples = 1000

# Generate features
rainfall = np.random.uniform(0, 500, n_samples)  # 0-500 mm
river_level = np.random.uniform(0, 10, n_samples)  # 0-10 meters
soil_moisture = np.random.uniform(0, 100, n_samples)  # 0-100%
urban_index = np.random.uniform(0, 1, n_samples)  # 0-1 index

# Create target: flood occurs when rainfall is high AND river level is high
flood_probability = (rainfall > 150) & (river_level > 5)
y = flood_probability.astype(int)

# Add some noise to make it more realistic
noise_indices = np.random.choice(n_samples, size=int(0.1 * n_samples), replace=False)
y[noise_indices] = 1 - y[noise_indices]

X = np.column_stack([rainfall, river_level, soil_moisture, urban_index])

print(f"Dataset shape: {X.shape}")
print(f"Flood cases: {y.sum()} ({100*y.sum()/len(y):.1f}%)")
print(f"No-flood cases: {(1-y).sum()} ({100*(1-y).sum()/len(y):.1f}%)")

# Split the data
print("\nSplitting data into train and test sets...")
X_train, X_test, y_train, y_test = train_test_split(X, y, test_size=0.2, random_state=42)

# Train the model
print("Training Logistic Regression model...")
model = LogisticRegression(random_state=42, max_iter=1000)
model.fit(X_train, y_train)

# Evaluate the model
print("\nEvaluating model...")
train_score = model.score(X_train, y_train)
test_score = model.score(X_test, y_test)

print(f"Train Accuracy: {train_score:.4f}")
print(f"Test Accuracy: {test_score:.4f}")

# Save the model
print("\nSaving model...")
pickle.dump(model, open('flood_model.pkl', 'wb'))

print("Flood detection model trained and saved successfully!")
print("File created: flood_model.pkl")
print("\nNote: This is a basic synthetic model. For production use, train with real flood detection data.")
