import os

class Config:
    SECRET_KEY = os.getenv("SECRET_KEY", "dev-secret-key-change-later")
    SQLALCHEMY_DATABASE_URI = "sqlite:///fintrack.db"
    SQLALCHEMY_TRACK_MODIFICATIONS = False