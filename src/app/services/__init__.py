# src\app\services\email_validation.py
def validate_email(email):
    # Implement your email validation logic here
    # For example, using a regular expression
    import re
    pattern = r'^[a-zA-Z0-9_.+-]+@[a-zA-Z0-9-]+\.[a-zA-Z0-9-.]+$'
    if re.match(pattern, email):
        return True
    else:
        return False

# src\app\services\service.py
from .email_validation import validate_email

def service():
    # Example service logic
    email = "example@example.com"
    if validate_email(email):
        print("Email is valid")
    else:
        print("Email is invalid")