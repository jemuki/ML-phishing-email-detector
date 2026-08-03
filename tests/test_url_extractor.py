from app.parser.url_extractor import URLExtractor

def test_url_extraction():
    text = "Visit https://google.com for info"

    urls = URLExtractor.extract(text)

    assert "https://google.com" in urls