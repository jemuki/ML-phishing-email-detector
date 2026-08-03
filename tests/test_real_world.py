import joblib

from app.core.risk_engine import compute_risk


model = joblib.load("models/phishing_text_model.pkl")
vectorizer = joblib.load("models/tfidf.pkl")


def predict(email_text):
   

    X = vectorizer.transform([email_text])

    
    # ml prediction
    prob = model.predict_proba(X)[0][1]

   
    # rule engine
    result = compute_risk(prob, email_text)

    risk = result["risk_score"]

    if risk >= 70:
        label = "HIGH RISK PHISHING"
    elif risk >= 50:
        label = "SUSPICIOUS"
    elif risk >= 25:
        label = "LOW RISK"
    else:
        label = "SAFE"

    return {
        "label": label,
        "risk_score": risk,
        "ml_confidence": round(prob * 100, 2),
        "features": result["features"],
        "url_analysis": result["url_analysis"],
        "reasons": result.get("reasons", [])
    }



# test emails

emails = [

    # Safe
    "Hi John, the meeting has been moved to Friday at 10am. Regards, Sarah",

    # Safe
    "Have you had tea?",

    # Safe
    """Hi John,

Let's meet tomorrow.

Regards,
Mary
""",

    # low risk
    "Please review the attached invoice for your account and confirm details.",
1
    # phishing
    "Verify your account immediately. Click https://bit.ly/freegift",

    # AI phishing
    "Security alert: unusual login detected. Confirm your identity or your account will be suspended permanently.",

    # fake domain
    "Please check this: https://goog1e.com",

    # fake payPal
    "Your PayPal account has been suspended. Login now: https://paypal-login-security.com",

    # ip address
    "Verify now: http://192.168.1.55/login",

    # trusted url
    "Please see our documentation at https://github.com/OpenAI",

    # new test
    "hello, did you go to the office today?"
]

# run tests

for i, email in enumerate(emails, 1):

    print("=" * 70)
    print(f"EMAIL {i}")
    print("=" * 70)
    print(email)

    result = predict(email)

    print("\nVerdict        :", result["label"])
    print("Risk Score     :", result["risk_score"])
    print("ML Confidence  :", f"{result['ml_confidence']}%")

    print("\nFeatures")
    for k, v in result["features"].items():
        print(f"  {k:20}: {v}")

    print("\nURL Analysis")

    if result["url_analysis"]["urls"]:
        for url in result["url_analysis"]["urls"]:
            print(f"  URL     : {url['url']}")
            print(f"  Domain  : {url['domain']}")
            print(f"  Score   : {url['risk_score']}")

            if url["reasons"]:
                print("  Reasons :")
                for reason in url["reasons"]:
                    print(f"      - {reason}")

            print()

    else:
        print("  No URLs detected.")

    if result["reasons"]:
        print("\nRisk Engine Reasons")
        for reason in result["reasons"]:
            print(f"  - {reason}")

    print()