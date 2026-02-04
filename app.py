from flask import Flask, render_template, request, jsonify
import joblib
import numpy as np

app = Flask(__name__)

# Load model and scaler
model = joblib.load("model.pkl")
scaler = joblib.load("scaler.pkl")

@app.route("/")
def home():
    return render_template("index.html")

@app.route("/predict", methods=["POST"])
def predict():
    data = request.json

    features = np.array([[
        float(data["voltage"]),
        float(data["current"]),
        float(data["power_factor"]),
        float(data["energy_consumption_kwh"])
    ]])

    scaled_features = scaler.transform(features)
    prob = model.predict_proba(scaled_features)[0][1]

    # 🚦 Decision logic
    if prob > 0.7:
        status = "Tamper Detected"
        color = "red"
    elif prob > 0.4 and prob < 0.7 :
        status = "Partial / Suspicious Tampering"
        color = "yellow"
    else:
        status = "No Tamper Detected"
        color = "green"


    return jsonify({
        "status": status,
        "probability": round(prob * 100, 2),
        "color": color
    })

if __name__ == "__main__":
    app.run(debug=True)
