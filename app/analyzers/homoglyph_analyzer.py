from urllib.parse import urlparse

# common substitutions used by attackers
HOMOGLYPHS = {
    "0": "o",
    "1": "l",
    "3": "e",
    "4": "a",
    "5": "s",
    "6": "g",
    "7": "t",
    "8": "b",
    "@": "a",
    "$": "s",
    "!": "i",
}

OFFICIAL_BRANDS = [
    "paypal",
    "google",
    "microsoft",
    "amazon",
    "apple",
    "github",
    "netflix",
    "facebook",
    "instagram",
    "linkedin",
    "dropbox",
    "office",
    "outlook",
]


def normalize(domain):
    """
    Replace common homoglyphs with their expected letters.
    """
    result = ""

    for ch in domain.lower():
        result += HOMOGLYPHS.get(ch, ch)

    return result


def analyze_homoglyph(url):

    parsed = urlparse(url)
    domain = parsed.netloc.lower()

    normalized = normalize(domain)

    score = 0
    reasons = []

    for brand in OFFICIAL_BRANDS:

        # Detect only if normalization changes the domain
        if normalized != domain:

            if brand in normalized and brand not in domain:

                score += 45

                reasons.append(
                    f"Possible homoglyph impersonation of '{brand}'"
                )

    return {
        "risk_score": score,
        "reasons": reasons,
    }