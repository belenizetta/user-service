# src\app\models\__init__.py
from .user import User
from .email import validate_email

# src\app\router.py
from .models import User
from .email import validate_email

def create_user(name, email):
    if not validate_email(email):
        raise ValueError("Invalid email address")
    user = User(name, email)
    return user