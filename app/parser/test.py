from app.parser.email_parser import EmailParser

parser = EmailParser()

email = parser.parse("sample.eml")

print(email["subject"])
print(email["from"])
print(email["body"][:500])