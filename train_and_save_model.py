import pandas as pd
from sklearn.tree import DecisionTreeClassifier
import pickle

# Load dataset
data = pd.read_csv("dataset.csv")

# Select ONLY the 6 features used in the website (mapped correctly)
X = data[[
    "age",        # Age
    "trestbps",   # Blood Pressure
    "chol",       # Cholesterol
    "exang",      # Exercise induced angina
    "cp",         # Chest pain (Pain)
    "thalach"     # Heart Rate
]]

# Target column
y = data["target"]

# Train model
model = DecisionTreeClassifier(random_state=42)
model.fit(X, y)

# Save TRAINED model (overwrite old one)
with open("models.pkl", "wb") as f:
    pickle.dump(model, f)

print("✅ Model retrained with correct 6 features and saved")
