from flask import Flask, request, jsonify
from flask_cors import CORS
import random

app = Flask(__name__)
CORS(app)

classes = ['cataract', 'diabetic_retinopathy', 'glaucoma', 'normal']

@app.route("/predict", methods=["POST"])
def predict():
    pred = random.choice(classes)
    confidence = round(random.uniform(0.85, 0.99), 2)

    return jsonify({
        "prediction": pred,
        "confidence": confidence
    })

if __name__ == "__main__":
    app.run()