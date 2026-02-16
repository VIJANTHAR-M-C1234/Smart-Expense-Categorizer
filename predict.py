import pickle

model = pickle.load(open("model.pkl", "rb"))
vectorizer = pickle.load(open("vectorizer.pkl", "rb"))

def predict_category(expense):

    expense = expense.lower()

    vector = vectorizer.transform([expense])

    prediction = model.predict(vector)

    return prediction[0]
