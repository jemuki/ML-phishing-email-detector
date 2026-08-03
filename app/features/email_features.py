import re
from urllib.parse import urlparse

# feature extraction engine
PHISHING_WORDS = [
    "urgent", "verify", "password", "login", "account",
    "bank", "invoice", "gift card", "bitcoin",
    "wire transfer", "click here", "confirm",
    "limited time", "suspended", "immediately"
]


def extract_urls(text):
    return re.findall(r"https?://[^\s]+", text)


def count_caps_ratio(text):
    if not text:
        return 0
    letters = sum(c.isalpha() for c in text)
    caps = sum(c.isupper() for c in text)
    return caps / letters if letters > 0 else 0


def phishing_keyword_score(text):
    text = text.lower()
    return sum(1 for w in PHISHING_WORDS if w in text)


def url_suspicion_score(text):
    urls = extract_urls(text)
    score = 0

    for url in urls:
        try:
            domain = urlparse(url).netloc.lower()

            if any(short in domain for short in ["bit.ly", "tinyurl", "t.co"]):
                score += 2

            if "login" in domain or "secure" in domain:
                score += 1

            if len(domain.split(".")) > 3:
                score += 1

        except:
            continue

    return score


def extract_all_features(text):
    return {
        "phishing_keywords": phishing_keyword_score(text),
        "url_count": len(extract_urls(text)),
        "url_risk": url_suspicion_score(text),
        "caps_ratio": count_caps_ratio(text),
        "length": len(text),
    }