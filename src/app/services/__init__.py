# src/app/services/test_user_service.py
    from src.app.services.user_service import UserService

    def test_user_service():
        user_service = UserService()
        user = user_service.get_user(1)
        assert user is not None
        print("Test passed: User retrieved successfully.")

    if __name__ == "__main__":
        test_user_service()