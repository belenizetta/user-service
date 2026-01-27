from src.app.models.user import User
from src.app.services.user_service import UserService

# Renombrar el campo 'password' a 'hashed_password' en el modelo de Usuario
User.__fields__.update({"hashed_password": User.__fields__.pop("password")})

# Actualizar todas las referencias en los servicios y esquemas
def update_user_service():
    # Actualizar el servicio de usuario
    UserService.__fields__.update({"hashed_password": UserService.__fields__.pop("password")})

def update_user_schema():
    # Actualizar el esquema de usuario
    User.__fields__.update({"hashed_password": User.__fields__.pop("password")})

# Ejecutar las funciones de actualización
update_user_service()
update_user_schema()