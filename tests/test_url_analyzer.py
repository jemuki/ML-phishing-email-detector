from app.core.url_analyzer import analyze_email_urls

emails = [

    "Meeting tomorrow at 2pm.",

    "Click https://bit.ly/freegift to claim your reward",

    "Login here http://192.168.1.55/login",

    "Verify at https://secure-login-paypal.verify-user-login.com",

    "Visit https://github.com for source code",

]

for email in emails:

    print("=" * 60)
    print(email)
    print()

    print(analyze_email_urls(email))