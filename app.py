from flask import Flask, request, jsonify
import joblib
import numpy as np

# Load trained model
model = joblib.load("models/cyber_model.pkl")

# Initialize app
app = Flask(__name__)

# Home route
@app.route('/')
def home():
    return "Cybersecurity Threat Detection API Running!"

# Prediction route
@app.route('/predict', methods=['POST'])
def predict():
    try:
        # Get JSON data
        data = request.get_json()

        # Convert input dictionary to list of values
        features = list(data.values())

        # Convert to numpy array and reshape
        features = np.array(features).reshape(1, -1)

        # Make prediction
        prediction = model.predict(features)

        # Convert result
        result = "Threat Detected" if prediction[0] == 1 else "Normal Traffic"

        return jsonify({"result": result})

    except Exception as e:
        return jsonify({"error": str(e)})

# Run server
if __name__ == '__main__':
    app.run(debug=True)