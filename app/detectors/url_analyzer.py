import re
import ipaddress
from urllib.parse import urlparse


class URLAnalyzer:

    SHORTENERS = {
        "bit.ly",
        "tinyurl.com",
        "goo.gl",
        "ow.ly",
        "t.co",
    }

    def analyze(self, urls):

        score = 0
        flags = []

        for url in urls:

            parsed = urlparse(url)

            domain = parsed.netloc.lower()

            # URL shortener
            if domain in self.SHORTENERS:
                score += 20
                flags.append(
                    f"URL shortener: {domain}"
                )

            # IP address URL
            try:
                ipaddress.ip_address(domain)

                score += 30
                flags.append(
                    f"IP address URL: {domain}"
                )

            except ValueError:
                pass

            # suspicious keywords
            suspicious_words = [
                "login",
                "verify",
                "secure",
                "update",
                "bank",
                "password",
            ]

            for word in suspicious_words:

                if word in url.lower():

                    score += 10

                    flags.append(
                        f"Keyword found: {word}"
                    )

        score = min(score, 100)

        return {
            "risk_score": score,
            "flags": flags,
        }