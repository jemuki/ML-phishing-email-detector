from app.features.email_features import extract_all_features
from app.core.url_analyzer import analyze_email_urls


def compute_risk(model_prob, text):
    
    # feature extraction
    features = extract_all_features(text)
    url_analysis = analyze_email_urls(text)

    
    # base ML score
    risk = 0

    # ML contributes at most 55 points
    risk += model_prob * 55

  
    # rule based amplification
    # positive evidence
    

    risk += features["phishing_keywords"] * 4
    risk += url_analysis["total_score"] * 0.8
    risk += features["url_count"] * 2
    risk += features["caps_ratio"] * 10

    
    # negative evidence
    # no suspicious urls
    if url_analysis["total_score"] == 0:
        risk -= 10

    # no phishing keywords
    if features["phishing_keywords"] == 0:
        risk -= 5

    # short conversational email
    if (
        features["length"] < 120 and
        features["url_count"] == 0 and
        features["phishing_keywords"] == 0
    ):
        risk -= 10

    # very little capitalization
    if features["caps_ratio"] < 0.05:
        risk -= 3

    # clamp between 0 and 100
    risk = max(0, min(100, risk))

    reasons = []

    if features["phishing_keywords"] > 0:
        reasons.append(
            f"{features['phishing_keywords']} phishing keywords detected"
        )

    if url_analysis["total_score"] > 0:
        reasons.append("Suspicious URL detected")

    if features["url_count"] == 0:
        reasons.append("No URLs found (-10)")

    if features["phishing_keywords"] == 0:
        reasons.append("No phishing keywords (-5)")

    return {
        "risk_score": round(risk, 2),
        "features": features,
        "url_analysis": url_analysis,
        "reasons": reasons
    }