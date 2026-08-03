import re
from urllib.parse import urlparse

from app.analyzers.brand_analyzer import analyze_brand
from app.analyzers.homoglyph_analyzer import analyze_homoglyph

SHORTENERS = {
    "bit.ly",
    "tinyurl.com",
    "t.co",
    "goo.gl",
    "is.gd",
    "ow.ly",
    "buff.ly",
    "rb.gy",
}


TRUSTED_DOMAINS = {
    "google.com",
    "microsoft.com",
    "apple.com",
    "amazon.com",
    "paypal.com",
    "github.com",
}


def extract_urls(text):
    return re.findall(r"https?://[^\s]+", text)


def analyze_url(url):

    parsed = urlparse(url)
    domain = parsed.netloc.lower()

    score = 0
    reasons = []

    # HTTPS
    if not url.startswith("https://"):
        score += 10
        reasons.append("Uses HTTP instead of HTTPS")

    # URL shortener
    if domain in SHORTENERS:
        score += 25
        reasons.append("URL shortener detected")

    # many subdomains
    if len(domain.split(".")) > 3:
        score += 15
        reasons.append("Many subdomains")

    # login keywords
    suspicious_words = [
        "login",
        "verify",
        "secure",
        "update",
        "signin",
        "bank",
        "account",
    ]

    lower_url = url.lower()

    for word in suspicious_words:
        if word in lower_url:
            score += 5
            reasons.append(f"Contains '{word}'")

    # IP address
    if re.match(r"^\d+\.\d+\.\d+\.\d+$", domain):
        score += 35
        reasons.append("Uses IP address")

    # brand impersonation analysis

    brand_result = analyze_brand(url)

    score += brand_result["risk_score"]
    reasons.extend(brand_result["reasons"])

    
    # homoglyph detection
    homoglyph_result = analyze_homoglyph(url)

    score += homoglyph_result["risk_score"]
    reasons.extend(homoglyph_result["reasons"])

    # trusted domains reduce false positives
    is_trusted = any(
    domain == trusted or domain.endswith("." + trusted)
    for trusted in TRUSTED_DOMAINS
    )

    if is_trusted:
        score = max(0, score - 10)

        score = min(score, 100)

    return {
        "url": url,
        "domain": domain,
        "risk_score": score,
        "reasons": reasons,
    }


def analyze_email_urls(email_text):

    urls = extract_urls(email_text)

    if not urls:
        return {
            "total_score": 0,
            "urls": [],
        }

    analyses = [analyze_url(url) for url in urls]

    total = max(a["risk_score"] for a in analyses)

    return {
        "total_score": total,
        "urls": analyses,
    }