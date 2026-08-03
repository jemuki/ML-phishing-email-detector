from app.ml.predict import predict_email

result = predict_email(
    """
    Your account has been locked.
    Verify immediately to restore access.
    """
)

print(result)