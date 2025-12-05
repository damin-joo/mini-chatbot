from flask import Flask, render_template, request, jsonify
import json
import numpy as np
import random
import nltk
from nltk.stem import WordNetLemmatizer
from tensorflow.keras.models import load_model
import os
from threading import Lock

app = Flask(__name__)

# Load NLP tools
lemmatizer = WordNetLemmatizer()
nltk.download("punkt")
nltk.download("punkt_tab")
nltk.download("wordnet")
nltk.download("omw-1.4")

# File paths
BASE = os.path.dirname(os.path.abspath(__file__))

model_path = os.path.join(BASE, "model", "chatbot_model.h5")
words_path = os.path.join(BASE, "data", "words.npy")
classes_path = os.path.join(BASE, "data", "classes.npy")
intents_path = os.path.join(BASE, "backend", "intents.json")

# Load trained model and data
model = load_model(model_path)
words = np.load(words_path, allow_pickle=True)
classes = np.load(classes_path, allow_pickle=True)
intents = json.loads(open(intents_path).read())
lock = Lock()

# ---------------------------------------------
# NLP Pipeline
def clean_text(text):
    tokens = nltk.word_tokenize(text)
    return [lemmatizer.lemmatize(w.lower()) for w in tokens]

def bag_of_words(text, vocab):
    tokens = clean_text(text)
    bow = [1 if w in tokens else 0 for w in vocab]
    return np.array(bow)

def predict_class(text):
    print("DEBUG: Entering predict_class")
    bow = bag_of_words(text, words)
    print(f"DEBUG: Bag of words generated. Len: {len(bow)}")
    
    input_data = np.array([bow])
    print(f"DEBUG: Input data shape: {input_data.shape}")
    
    try:
        # Print expected input shape (ignoring batch dimension)
        print(f"DEBUG: Model expected input shape: {model.input_shape}")
    except Exception as e:
        print(f"DEBUG: Could not check model shape: {e}")

    with lock:
        # Use model() instead of model.predict() for single-sample inference
        # This avoids some threading issues with Keras in Flask
        res = model(input_data, training=False)[0].numpy()
    
    print("DEBUG: Model prediction complete")
    thresh = 0.5
    results = [[i, r] for i, r in enumerate(res) if r > thresh]
    results.sort(key=lambda x: x[1], reverse=True)
    return [classes[r[0]] for r in results]

def get_response(intents_list):
    if not intents_list:
        return "Sorry, I don't understand."
    tag = intents_list[0]
    for item in intents["intents"]:
        if item["tag"] == tag:
            return random.choice(item["responses"])

# ---------------------------------------------
# Routes
@app.route("/")
def home():
    return render_template("index.html")

# Chat API
@app.route("/chat", methods=["POST"])
def chat():
    user_msg = request.json["message"]
    print("1: "+user_msg)
    intents_list = predict_class(user_msg)
    print("2: ", intents_list)
    bot_response = get_response(intents_list)
    print("3: ", bot_response)
    return jsonify({"reply": bot_response})

if __name__ == "__main__":
    # Disable reloader to prevent double-loading the model
    app.run(debug=True, port=5002, use_reloader=False)