from urllib.parse import urlparse
import re

# official domains of common brands
OFFICIAL_BRANDS = {
    "paypal": "paypal.com",
    "microsoft": "microsoft.com",
    "google": "google.com",
    "apple": "apple.com",
    "amazon": "amazon.com",
    "netflix": "netflix.com",
    "facebook": "facebook.com",
    "instagram": "instagram.com",
    "linkedin": "linkedin.com",
    "dropbox": "dropbox.com",
    "dhl": "dhl.com",
    "fedex": "fedex.com",
    "ups": "ups.com",
    "bankofamerica": "bankofamerica.com",
    "chase": "chase.com",
    "wellsfargo": "wellsfargo.com",
    "outlook": "outlook.com",
    "office365": "office.com"
}


def normalize(text):
    """
    Replace common phishing character substitutions.
    """

    substitutions = {
        "0": "o",
        "1": "l",
        "3": "e",
        "5": "s",
        "@": "a",
        "$": "s"
    }

    for old, new in substitutions.items():
        text = text.replace(old, new)

    return text.lower()


def analyze_brand(url):

    parsed = urlparse(url)
    domain = parsed.netloc.lower()

    normalized = normalize(domain)

    score = 0
    reasons = []

    for brand, official_domain in OFFICIAL_BRANDS.items():

        if brand in normalized:

            if not normalized.endswith(official_domain):

                score += 40

                reasons.append(
                    f"Impersonates {brand} but is not {official_domain}"
                )

    return {
        "domain": domain,
        "risk_score": score,
        "reasons": reasons
    }