import joblib

model = joblib.load(
    "models/phishing_text_model.pkl"
)

vectorizer = joblib.load(
    "models/tfidf.pkl"
)


def predict_email(text):

    X = vectorizer.transform([text])

    prediction = model.predict(X)[0]

    confidence = max(
        model.predict_proba(X)[0]
    )

    return {
        "prediction": int(prediction),
        "confidence": float(confidence)
    }