from src.app.models.user import User
from src.app.models.exceptions import UserAlreadyExistsError

def register_user(email):
    try:
        user = User(email)
        user.save()
        return user
    except UserAlreadyExistsError:
        return {"error": "Email already exists", "status": 400}