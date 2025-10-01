from flask import Flask, request, jsonify
import pandas as pd
import pickle
from sklearn.model_selection import train_test_split
from sklearn.linear_model import LogisticRegression
from sklearn.metrics import accuracy_score
import os

app = Flask(__name__)
MODEL_PATH = "model.pkl"

# ---------- Train API ----------
@app.route("/train", methods=["POST"])
def train_model():
    if "file" not in request.files:
        return jsonify({"error": "No file uploaded"}), 400
    
    file = request.files["file"]
    df = pd.read_csv(file)

    # Features and Target
    X = df[["Income", "Credit_Score", "Loan_Amount"]]
    y = df["Loan_Status"]

    # Split into train/test
    X_train, X_val, y_train, y_val = train_test_split(X, y, test_size=0.2, random_state=42)

    # Train Model
    model = LogisticRegression()
    model.fit(X_train, y_train)

    # Evaluate
    y_pred = model.predict(X_val)
    acc = accuracy_score(y_val, y_pred)

    # Save Model
    with open(MODEL_PATH, "wb") as f:
        pickle.dump(model, f)

    return jsonify({"message": "Model trained successfully", "accuracy": acc})


# ---------- Test API ----------
@app.route("/test", methods=["POST"])
def test_model():

    print("Request files:", request.files)   # 👈 Debug
    print("Form keys:", request.form)        # 👈 Debug

    for key, f in request.files.items():
       print("Key:", key, "Filename:", f.filename)
 
    if not os.path.exists(MODEL_PATH):
        return jsonify({"error": "Model not trained yet"}), 400
    
    if "file" not in request.files:
        return jsonify({"error": "No file uploaded"}), 400
    
    file = request.files["file"]
    df = pd.read_csv(file)

    X_test = df[["Income", "Credit_Score", "Loan_Amount"]]
    y_test = df["Loan_Status"]

    with open(MODEL_PATH, "rb") as f:
        model = pickle.load(f)

    y_pred = model.predict(X_test)
    acc = accuracy_score(y_test, y_pred)

    return jsonify({"accuracy": acc})


# ---------- Predict API ----------
@app.route("/predict", methods=["POST"])
def predict():
    if not os.path.exists(MODEL_PATH):
        return jsonify({"error": "Model not trained yet"}), 400

    data = request.get_json()
    df = pd.DataFrame([data])  # Convert dict to DataFrame

    with open(MODEL_PATH, "rb") as f:
        model = pickle.load(f)

    prediction = model.predict(df)[0]
    return jsonify({"prediction": int(prediction)})


if __name__ == "__main__":
    app.run(debug=True)
