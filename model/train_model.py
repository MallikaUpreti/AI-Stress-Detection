# model/train_model.py

import os
import pandas as pd
import numpy as np
import joblib

from sklearn.model_selection import train_test_split
from sklearn.ensemble import RandomForestClassifier
from sklearn.metrics import classification_report, accuracy_score

# --------------------------------------------------
# SET BASE DIRECTORY (PROJECT ROOT)
# --------------------------------------------------
BASE_DIR = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))

# --------------------------------------------------
# LOAD DATA
# --------------------------------------------------
data_path = os.path.join(BASE_DIR, "data", "stress_data.csv")
data = pd.read_csv(data_path)

# Strip any accidental spaces in column names
data.columns = data.columns.str.strip()

# --------------------------------------------------
# PREPARE FEATURES AND TARGET
# --------------------------------------------------
X = data.drop("stress", axis=1)  # All columns except target
y = data["stress"]               # Target column

# --------------------------------------------------
# TRAIN TEST SPLIT
# --------------------------------------------------
X_train, X_test, y_train, y_test = train_test_split(
    X, y, test_size=0.2, random_state=42
)

# --------------------------------------------------
# TRAIN MODEL
# --------------------------------------------------
model = RandomForestClassifier(random_state=42)
model.fit(X_train, y_train)

# --------------------------------------------------
# EVALUATE MODEL
# --------------------------------------------------
y_pred = model.predict(X_test)

accuracy = accuracy_score(y_test, y_pred)
print(f"\nAccuracy: {round(accuracy * 100, 2)} %\n")

print(classification_report(y_test, y_pred))

# --------------------------------------------------
# SAVE MODEL
# --------------------------------------------------
saved_model_dir = os.path.join(BASE_DIR, "saved_model")
os.makedirs(saved_model_dir, exist_ok=True)

model_path = os.path.join(saved_model_dir, "stress_model.pkl")
joblib.dump(model, model_path)

print("Model saved successfully at:", model_path)
