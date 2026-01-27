from src.app.models import User

def create_user(user_data):
    user = User(
        name=user_data['name'],
        email=user_data['email'],
        timezone=user_data['timezone']  # Add this line
    )
    user.save()
    return user