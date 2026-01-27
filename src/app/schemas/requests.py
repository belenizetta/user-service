from pydantic import BaseModel, EmailStr, ConfigDict
import psycopg2

class UserCreateRequest(BaseModel):
    name: str
    email: EmailStr
    password: str

    model_config = ConfigDict(
        json_schema_extra={
            "examples": [
                {"name": "Alice", "email": "alice@example.com", "password": "secret"}
            ]
        }
    )

class UserUpdateRequest(BaseModel):
    name: str | None = None
    email: EmailStr | None = None
    password: str | None = None

    model_config = ConfigDict(
        json_schema_extra={
            "examples": [
                {"name": "Alice Smith", "email": "alice.smith@example.com", "password": "newsecret"}
            ]
        }
    )

# Database connection configuration
DATABASE_URL = "postgresql://username:password@localhost:5432/mydatabase"

# Function to create a new user
def create_user(name, email, password):
    conn = psycopg2.connect(DATABASE_URL)
    cursor = conn.cursor()
    query = "INSERT INTO users (name, email, password) VALUES (%s, %s, %s)"
    cursor.execute(query, (name, email, password))
    conn.commit()
    cursor.close()
    conn.close()

# Function to update a user
def update_user(user_id, name=None, email=None, password=None):
    conn = psycopg2.connect(DATABASE_URL)
    cursor = conn.cursor()
    query = "UPDATE users SET name = %s, email = %s, password = %s WHERE id = %s"
    cursor.execute(query, (name, email, password, user_id))
    conn.commit()
    cursor.close()
    conn.close()

# Function to delete a user
def delete_user(user_id):
    conn = psycopg2.connect(DATABASE_URL)
    cursor = conn.cursor()
    query = "DELETE FROM users WHERE id = %s"
    cursor.execute(query, (user_id,))
    conn.commit()
    cursor.close()
    conn.close()