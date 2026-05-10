import pandas as pd
from sklearn.preprocessing import LabelEncoder
from sklearn.ensemble import RandomForestClassifier
from sklearn.model_selection import train_test_split
from sklearn.metrics import accuracy_score
import joblib
import os

# -----------------------------
# Load Dataset
# -----------------------------
df = pd.read_csv("../data/accidents.csv")

# -----------------------------
# Feature Engineering
# -----------------------------
df["date"] = pd.to_datetime(df["date"])

df["hour"] = pd.to_datetime(df["time"]).dt.hour

# -----------------------------
# Encoding
# -----------------------------
label_encoders = {}

categorical_columns = [
    "district",
    "vehicle_type",
    "weather",
    "road_condition",
    "severity"
]

for col in categorical_columns:
    le = LabelEncoder()

    df[col] = le.fit_transform(df[col])

    label_encoders[col] = le

# -----------------------------
# Features & Target
# -----------------------------
X = df[
    [
        "district",
        "vehicle_type",
        "weather",
        "road_condition",
        "casualties",
        "hour"
    ]
]

y = df["severity"]

# -----------------------------
# Train/Test Split
# -----------------------------
X_train, X_test, y_train, y_test = train_test_split(
    X,
    y,
    test_size=0.2,
    random_state=42
)

# -----------------------------
# Model Training
# -----------------------------
model = RandomForestClassifier(
    n_estimators=100,
    random_state=42
)

model.fit(X_train, y_train)

# -----------------------------
# Evaluation
# -----------------------------
predictions = model.predict(X_test)

accuracy = accuracy_score(y_test, predictions)

print(f"Model Accuracy: {accuracy * 100:.2f}%")

# -----------------------------
# Create models folder
# -----------------------------
os.makedirs("models", exist_ok=True)

# -----------------------------
# Save Model
# -----------------------------
joblib.dump(model, "accident_severity_model.pkl")

# -----------------------------
# Save Encoders
# -----------------------------
joblib.dump(label_encoders, "label_encoders.pkl")

print("Model and encoders saved successfully.")