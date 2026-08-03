import joblib

model = joblib.load("models/phishing_text_model.pkl")
vectorizer = joblib.load("models/tfidf.pkl")

print("Model expects:", model.n_features_in_)
print("Vectorizer produces:", len(vectorizer.get_feature_names_out()))