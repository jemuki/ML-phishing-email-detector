class FeatureExtractor:

    def extract(
        self,
        email,
        header_result,
        url_result,
        urls
    ):

        features = {}

        features["body_length"] = len(
            email.get("body", "")
        )

        features["subject_length"] = len(
            email.get("subject", "")
        )

        features["url_count"] = len(urls)

        features["attachment_count"] = len(
            email.get("attachments", [])
        )

        features["header_risk"] = header_result[
            "risk_score"
        ]

        features["url_risk"] = url_result[
            "risk_score"
        ]

        return features