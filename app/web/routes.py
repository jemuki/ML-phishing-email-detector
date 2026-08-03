from flask import Flask, render_template, request, jsonify
import joblib

from app.core.risk_engine import compute_risk

app = Flask(
    __name__,
    template_folder="../../templates",
    static_folder="../../static"
)

# load once when the server starts
model = joblib.load("models/phishing_text_model.pkl")
vectorizer = joblib.load("models/tfidf.pkl")


@app.route("/")
def home():
    return render_template("index.html")


@app.route("/analyze", methods=["POST"])
def analyze():

    data = request.get_json()

    subject = data.get("subject", "")
    body = data.get("email", "")

    email_text = subject + "\n\n" + body

    X = vectorizer.transform([email_text])

    probability = model.predict_proba(X)[0][1]

    result = compute_risk(probability, email_text)

    risk = result["risk_score"]

    if risk >= 70:
        verdict = "HIGH RISK PHISHING"

    elif risk >= 50:
        verdict = "SUSPICIOUS"

    elif risk >= 25:
        verdict = "LOW RISK"

    else:
        verdict = "SAFE"

    return jsonify({

        "verdict": verdict,

        "risk_score": risk,

        "ml_confidence": round(probability * 100, 2),

        "features": result["features"],

        "url_analysis": result["url_analysis"]

    })