import pandas as pd
import joblib

from sklearn.feature_extraction.text import TfidfVectorizer
from sklearn.model_selection import train_test_split
from sklearn.linear_model import LogisticRegression
from sklearn.metrics import classification_report


# load dataset
df = pd.read_csv("datasets/mydata.csv")

# features and labels
X = df["text"]
y = df["label"]

# convert text into numbers
vectorizer = TfidfVectorizer(
    max_features=5000,
    stop_words="english"
)

X = vectorizer.fit_transform(X)

# split dataset
X_train, X_test, y_train, y_test = train_test_split(
    X,
    y,
    test_size=0.2,
    random_state=42
)

# train model
model = LogisticRegression(max_iter=1000)

model.fit(X_train, y_train)

# evaluate
predictions = model.predict(X_test)

print(classification_report(y_test, predictions))

# save model
joblib.dump(
    model,
    "models/phishing_text_model.pkl"
)

joblib.dump(
    vectorizer,
    "models/tfidf.pkl"
)

print("Training complete.")