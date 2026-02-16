import pandas as pd
import pickle
import re

from sklearn.feature_extraction.text import TfidfVectorizer
from sklearn.linear_model import LogisticRegression

print("Training high-accuracy model...")

# Load data
data = pd.read_csv("dataset.csv")

# Clean text
def clean(text):
    text = text.lower()
    text = re.sub(r'[^a-z\s]', '', text)
    return text

data["expense"] = data["expense"].apply(clean)

X = data["expense"]
y = data["category"]

# Vectorizer optimized for small dataset
vectorizer = TfidfVectorizer(
    ngram_range=(1,2),
    max_features=1000
)

X_vector = vectorizer.fit_transform(X)

# Optimized model
model = LogisticRegression(
    max_iter=2000,
    C=10
)

model.fit(X_vector, y)

# Save
pickle.dump(model, open("model.pkl","wb"))
pickle.dump(vectorizer, open("vectorizer.pkl","wb"))

print("Model trained successfully!")
