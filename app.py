from flask import Flask, request, jsonify, render_template
import joblib
from lime.lime_text import LimeTextExplainer
from sklearn.pipeline import make_pipeline
import numpy as np

app = Flask(__name__)

# Load Model
try:
    model = joblib.load('model.pkl')
    vectorizer = joblib.load('vectorizer.pkl')
    # Create a pipeline for LIME (LIME expects a raw text -> proba function)
    c = make_pipeline(vectorizer, model)
except Exception as e:
    print(f"Error loading model: {e}")
    print("Please run 'python train_model.py' first.")
    model = None
    vectorizer = None

@app.route('/')
def home():
    return render_template('index.html')

@app.route('/predict', methods=['POST'])
def predict():
    if not model:
        return jsonify({'error': 'Model not loaded'}), 500

    data = request.json
    text = data.get('text', '')

    if not text:
        return jsonify({'error': 'No text provided'}), 400

    # 1. Prediction
    # Classes are usually ['Fake', 'Real'] or sorted alphabetically.
    # Let's check classes_
    classes = model.classes_
    proba = model.predict_proba(vectorizer.transform([text]))[0]
    
    # Get the class with higher probability
    prediction_index = np.argmax(proba)
    prediction_label = classes[prediction_index]
    confidence_score = proba[prediction_index]

    # 2. Explanation (LIME)
    explainer = LimeTextExplainer(class_names=classes)
    
    # exp.as_list() returns [('word', weight), ('other', -weight)...]
    # We pass the pipeline's predict_proba
    exp = explainer.explain_instance(text, c.predict_proba, num_features=6)
    explanation_list = exp.as_list()

    return jsonify({
        'label': prediction_label,
        'confidence': f"{confidence_score*100:.1f}",
        'explanation': explanation_list
    })

if __name__ == '__main__':
    app.run(debug=True)
