from app.analyzers.brand_analyzer import analyze_brand

tests = [

    "https://paypal.com",

    "https://paypal-login-security.com",

    "https://secure-paypal.verify-login.ru",

    "https://microsoft.com",

    "https://micr0soft-login.net",

    "https://google-login-security.com",

    "https://amazonverify.co",

    "https://github.com"

]

for url in tests:

    print("=" * 60)
    print(url)
    print(analyze_brand(url))