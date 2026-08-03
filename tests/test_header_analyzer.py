from app.detectors.header_analyzer import HeaderAnalyzer
from app.parser.email_parser import EmailParser


def test_header_analyzer():

    parser = EmailParser()
    analyzer = HeaderAnalyzer()

    email = parser.parse("sample.eml")

    result = analyzer.analyze(email)

    print(result)

    assert "risk_score" in result
    assert isinstance(result["risk_score"], int)