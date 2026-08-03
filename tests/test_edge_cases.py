from app.ml.predict import predict_email

emails = {

    "legitimate_meeting": """
    Hi James,

    The meeting has been moved to Friday at 10 AM.

    Regards,
    Sarah
    """,

    "legitimate_invoice": """
    Hello,

    Attached is the invoice for the completed work.

    Thank you.

    Finance Team
    """,

    "credential_harvesting": """
    Your account has been locked.

    Verify your password immediately.
    """,

    "urgency_attack": """
    Act now.

    Your access expires today.
    """,

    "financial_scam": """
    Congratulations.

    You have won $10,000.
    """
}

for name, text in emails.items():

    result = predict_email(text)

    print(f"\n{name}")
    print(result)