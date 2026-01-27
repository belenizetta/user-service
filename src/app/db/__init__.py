# src/app/db/__init__.py

from sqlalchemy import create_engine
from sqlalchemy.orm import sessionmaker

# Create a PostgreSQL engine
engine = create_engine('postgresql://username:password@localhost:5432/database_name')

# Create a sessionmaker bound to the engine
Session = sessionmaker(bind=engine)

# Add the session to the __all__ list
__all__ = ["Session"]