from app.ml.predict import predict_email

emails = [

    """
    Hi James,

    The meeting has been moved to Friday
    at 10 AM.

    Regards,
    Sarah
    """,

    """
    Your account has been suspended.

    Verify immediately using the secure
    link below.
    """,

    """
    Dear Employee,

    During a routine security review we
    identified unusual authentication
    activity associated with your account.

    Please review your account settings
    and confirm your identity within
    24 hours.
    """
]

for email in emails:

    result = predict_email(email)

    print("\nEMAIL:")
    print(email[:100])

    print("\nRESULT:")
    print(result)

    print("-" * 50)