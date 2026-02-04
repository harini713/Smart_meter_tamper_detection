import pandas as pd
from sklearn.model_selection import train_test_split
from sklearn.preprocessing import StandardScaler
from sklearn.linear_model import LogisticRegression
from sklearn.metrics import accuracy_score, classification_report
df = pd.read_csv("d:/Users/DEVI/Downloads/smart_meter_tampering_balanced1.csv")
X = df[
    [
        "voltage",
        "current",
        "power_factor",
        "energy_consumption_kwh"
    ]
]
y = df["tamper_flag"]
X_train, X_test, y_train, y_test = train_test_split(
    X, y,
    test_size=0.3,
    random_state=42,
    stratify=y
)
scaler = StandardScaler()
X_train = scaler.fit_transform(X_train)
X_test = scaler.transform(X_test)
model = LogisticRegression(
    max_iter=100,
    C=0.2,              # lower C = simpler model
    solver="liblinear"
)
model.fit(X_train, y_train)

# Predictions
y_pred = model.predict(X_test)
accuracy = accuracy_score(y_test, y_pred)
print("Model Accuracy:", accuracy)

print("\nClassification Report:\n")
print(classification_report(y_test, y_pred)) 
import joblib

joblib.dump(model, "model.pkl")
joblib.dump(scaler, "scaler.pkl")
