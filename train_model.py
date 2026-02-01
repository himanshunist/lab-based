import pandas as pd
from sklearn.feature_extraction.text import TfidfVectorizer
from sklearn.linear_model import LogisticRegression
from sklearn.pipeline import make_pipeline
import joblib
import os

# 1. Create a dummy dataset (since we don't have a massive CSV yet)
# In a real scenario, we would load this: df = pd.read_csv("fake_news.csv")
data = {
    'text': [
        "The government is hiding aliens in Area 51.", 
        "Scientists discover new species of frog in Amazon rainforest.",
        "Celebrity X passed away today at age 99.", 
        "NASA confirms earth is actually flat and rests on a turtle.",
        "Stock market reached an all-time high today due to tech rally.",
        "Doctors say eating 10kg of chocolate daily cures cancer.",
        "Local elections are scheduled for next Tuesday.",
        "Study shows drinking water helps hydration.",
        "5G towers are controlling your thoughts via microchips.",
        "President announces new infrastructure bill to support bridges.",
        "Shark discovered in local swimming pool found to be mechanical spy.",
        "New library opens in downtown district with free wifi.",
        "Man builds time machine out of cardboard box and visits 1999.",
        "Weather forecast predicts heavy rain for the weekend."
    ],
    'label': [
        "Fake", "Real", "Fake", "Fake", "Real", "Fake", "Real", "Real", "Fake", "Real", "Fake", "Real", "Fake", "Real"
    ]
}

df = pd.DataFrame(data)

# 2. Preprocess and Vectorize
# We use TF-IDF which converts text to numbers based on word importance
vectorizer = TfidfVectorizer(stop_words='english', lowercase=True)

# 3. Model
# Logistic Regression is great because it gives us 'predict_proba', the % confidence.
model = LogisticRegression(class_weight='balanced')

# 4. Train
print("Training model on dummy dataset...")
X = df['text']
y = df['label']

X_vec = vectorizer.fit_transform(X)
model.fit(X_vec, y)

print("Model trained.")
print(f"Accuracy on training set: {model.score(X_vec, y)*100:.2f}%")

# 5. Save Model and Vectorizer
print("Saving artifacts...")
joblib.dump(model, 'model.pkl')
joblib.dump(vectorizer, 'vectorizer.pkl')
print("Done! 'model.pkl' and 'vectorizer.pkl' are ready.")
