import pandas as pd
import joblib
from sklearn.calibration import CalibratedClassifierCV


from sklearn.model_selection import train_test_split
from sklearn.feature_extraction.text import TfidfVectorizer
from sklearn.linear_model import LogisticRegression
from sklearn.metrics import (
    classification_report,
    
)

# handcrafted phishing keywords

PHISHING_WORDS = [
    "urgent",
    "verify",
    "password",
    "login",
    "account",
    "bank",
    "invoice",
    "gift card",
    "bitcoin",
    "wire transfer",
    "click here",
    "confirm",
    "limited time",
]





# load dataset
print("Loading dataset...")

df = pd.read_csv(
    "datasets/newdata.csv",
    encoding="utf-8",
    on_bad_lines="skip"
)

print(f"Rows loaded: {len(df)}")


# Keep required columns
df = df[["Email Text", "Email Type"]]

# Convert labels
df["label"] = df["Email Type"].map({
    "Safe Email": 0,
    "Phishing Email": 1
})

# clean dataset
df = df.dropna(subset=["Email Text", "label"])

df["Email Text"] = df["Email Text"].astype(str)

df = df.drop_duplicates(subset=["Email Text"])

# add phishing score
print("\nDataset after cleaning:")
print(df["label"].value_counts())
print(f"Total clean emails: {len(df)}")

# features and labels
X_text = df["Email Text"]
y = df["label"]

# TF-IDF
print("\nBuilding TF-IDF matrix...")
vectorizer = TfidfVectorizer(
    max_features=10000,
    stop_words="english",
    lowercase=True,
    strip_accents="unicode",
    ngram_range=(1, 2),
    min_df=2,
    max_df=0.95,
    sublinear_tf=True
)

X_tfidf = vectorizer.fit_transform(X_text)

print("TF-IDF complete.")
print(f"Matrix shape: {X_tfidf.shape}")

# Combine TF-IDF with phishing score

X = X_tfidf

# train/test split

X_train, X_test, y_train, y_test = train_test_split(
    X,
    y,
    test_size=0.20,
    random_state=42,
    stratify=y
)

# train model
print("\nTraining model...")

base_model = LogisticRegression(
    solver="liblinear",
    class_weight="balanced",
    max_iter=2000,
    random_state=42
)

model = CalibratedClassifierCV(
    estimator=base_model,
    method="sigmoid",
    cv=5
)

model.fit(X_train, y_train)

feature_names = vectorizer.get_feature_names_out()

# Get the first calibrated classifier
lr = model.calibrated_classifiers_[0].estimator

coef = lr.coef_[0]

top_phishing = sorted(
    zip(feature_names, coef),
    key=lambda x: x[1],
    reverse=True
)[:30]

top_safe = sorted(
    zip(feature_names, coef),
    key=lambda x: x[1]
)[:30]

print("\nTop phishing indicators:")
for word, weight in top_phishing:
    print(f"{word:30} {weight:.3f}")

print("\nTop safe indicators:")
for word, weight in top_safe:
    print(f"{word:30} {weight:.3f}")

print("Training complete.")

# Predictions

predictions = model.predict(X_test)

probabilities = model.predict_proba(X_test)[:, 1]

print("\nClassification Report\n")

print(classification_report(
    y_test,
    predictions
))


# show lowest confidence samples

results = pd.DataFrame({
    "Actual": y_test.values,
    "Prediction": predictions,
    "Confidence": probabilities
})

print("\nLowest confidence predictions:\n")

print(
    results.sort_values(
        by="Confidence"
    ).head(10)
)

# Save model
joblib.dump(model, "models/phishing_text_model.pkl")
joblib.dump(vectorizer, "models/tfidf.pkl")

print("\nVocabulary size:", len(vectorizer.vocabulary_))

print("\nModel saved successfully.")