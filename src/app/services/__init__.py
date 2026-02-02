from src.app.services.user import UserService
from src.app.services.user import UserAlreadyExistsError

def register_user(email):
    try:
        UserService.register(email)
    except UserAlreadyExistsError:
        raise ValueError("Email already exists")
    return "User registered successfully"