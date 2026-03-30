from flask import Flask, request, jsonify, render_template
import pickle
import numpy as np

app = Flask(__name__)

model = pickle.load(open("model.pkl", "rb"))

@app.route("/")
def home():
    return render_template("index.html")

# API (already exists)
@app.route("/predict", methods=["POST"])
def predict():
    data = request.get_json()
    features = np.array(data["input"]).reshape(1, -1)
    prediction = model.predict(features)[0]
    return jsonify({"prediction": int(prediction)})

# NEW: Form-based prediction
@app.route("/predict_form", methods=["POST"])
def predict_form():
    pclass = int(request.form["pclass"])
    age = float(request.form["age"])
    fare = float(request.form["fare"])

    features = np.array([[pclass, age, fare]])
    prediction = model.predict(features)[0]

    result = "Survived 🟢" if prediction == 1 else "Not Survived 🔴"

    return render_template("index.html", prediction=result)

if __name__ == "__main__":
    app.run(host="0.0.0.0", port=5000)