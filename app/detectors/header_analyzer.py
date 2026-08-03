import re
from urllib.parse import urlparse


class HeaderAnalyzer:

    def analyze(self, email):

        score = 0
        flags = []

        headers = email.get("headers", {})

        from_email = self._extract_email(
            email.get("from")
        )

        reply_to = self._extract_email(
            headers.get("Reply-To")
        )

        # 1. reply to mismatch
        if reply_to and from_email:
            if reply_to != from_email:
                score += 20
                flags.append("Reply-To mismatch")

        # 2. SPF / DKIM / DMARC checks
        auth_results = headers.get(
            "Authentication-Results", ""
        ).lower()

        if "spf=fail" in auth_results:
            score += 25
            flags.append("SPF fail")

        if "dkim=fail" in auth_results:
            score += 25
            flags.append("DKIM fail")

        if "dmarc=fail" in auth_results:
            score += 25
            flags.append("DMARC fail")

        # 3. domain mismatch check
        if from_email:
            domain = from_email.split("@")[-1]

            if self._is_suspicious_domain(domain):
                score += 15
                flags.append("Suspicious domain")

        # cap score
        score = min(score, 100)

        return {
            "risk_score": score,
            "flags": flags
        }

    def _extract_email(self, value):
        if not value:
            return None

        match = re.search(
            r"[\w\.-]+@[\w\.-]+",
            str(value)
        )

        return match.group(0) if match else None

    def _is_suspicious_domain(self, domain):
        suspicious_keywords = [
            "secure",
            "login",
            "verify",
            "update",
            "bank"
        ]

        return any(
            word in domain.lower()
            for word in suspicious_keywords
        )