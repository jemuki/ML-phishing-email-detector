
import re


class URLExtractor:

    URL_PATTERN = r"https?://[^\s]+"

    @classmethod
    def extract(cls, text):

        return re.findall(
            cls.URL_PATTERN,
            text
        )