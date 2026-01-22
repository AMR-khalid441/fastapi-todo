import os
from sqlalchemy import create_engine
from sqlalchemy.orm import sessionmaker, declarative_base

# Make the DB file live inside the package folder, not depending on CWD
BASE_DIR = os.path.dirname(os.path.abspath(__file__))
DB_FILENAME = "todos.db"
DB_PATH = os.path.join(BASE_DIR, DB_FILENAME)

# Use absolute path for sqlite URI
SQLALCHEMY_DATABASE_URL = f"sqlite:///{DB_PATH}"

# For sqlite, required connect arg
connect_args = {"check_same_thread": False}

engine = create_engine(SQLALCHEMY_DATABASE_URL, connect_args=connect_args)

# Session factory
SessionLocal = sessionmaker(autocommit=False, autoflush=False, bind=engine)

# Base class for models
Base = declarative_base()
