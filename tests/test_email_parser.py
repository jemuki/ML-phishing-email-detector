from app.parser.email_parser import EmailParser

def test_email_parser():
    parser = EmailParser()

    email = parser.parse("sample.eml")

    assert email["subject"] is not None
    assert email["body"] is not None