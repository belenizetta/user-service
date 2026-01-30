# src\app\models\__init__.py
from .user import User
from .email_validation import validate_email

# src\app\router\users.py
from .models.user import User
from .models.email_validation import validate_email

def create_user(email):
    if not validate_email(email):
        raise ValueError("Invalid email address")
    user = User(email)
    return user