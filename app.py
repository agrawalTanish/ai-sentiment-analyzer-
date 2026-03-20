import os
import pickle
import numpy as np
import tensorflow as tf
from flask import Flask, render_template, request
from tensorflow.keras.preprocessing.sequence import pad_sequences

# =========================
# PATHS
# =========================
BASE_DIR = os.path.dirname(os.path.abspath(__file__))
TOKENIZER_PATH = os.path.join(BASE_DIR, "ml_models", "tokenizer.pkl")

MAXLEN = 200

# =========================
# LOAD MODEL
# =========================
from tensorflow.keras.models import Sequential
from tensorflow.keras.layers import Embedding, Bidirectional, LSTM, Dense, Dropout

# Rebuild SAME architecture
model = Sequential([
    Embedding(input_dim=10000, output_dim=128, input_length=200),
    Bidirectional(LSTM(64, return_sequences=True)),
    Bidirectional(LSTM(64)),
    Dense(64, activation='relu'),
    Dropout(0.5),
    Dense(1, activation='sigmoid')
])

# Build model first (VERY IMPORTANT)
model.build(input_shape=(None, 200))

# Now load weights
model.load_weights(os.path.join(BASE_DIR, "ml_models", "model.weights.h5"))

with open(TOKENIZER_PATH, "rb") as f:
    tokenizer = pickle.load(f)

# =========================
# PREDICT FUNCTION
# =========================
def predict_sentiment(text):
    seq = tokenizer.texts_to_sequences([text])
    padded = pad_sequences(seq, maxlen=MAXLEN, padding='post')

    prob = model.predict(padded)[0][0]
    label = "Positive 😊" if prob > 0.5 else "Negative 😠"

    return label, round(float(prob), 3)

# =========================
# FLASK APP
# =========================
app = Flask(__name__)

@app.route("/", methods=["GET", "POST"])
def index():
    result = None

    if request.method == "POST":
        text = request.form.get("review")

        if text and text.strip():
            label, confidence = predict_sentiment(text)
            result = {
                "text": text,
                "label": label,
                "confidence": confidence
            }

    return render_template("index.html", result=result)


if __name__ == "__main__":
    app.run(debug=True)