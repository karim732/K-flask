import os
from dotenv import load_dotenv
from datetime import timedelta
load_dotenv()

class Config:
    SQLALCHEMY_DATABASE_URI = (
        f"postgresql://{os.getenv('DB_USER')}:{os.getenv('DB_PASSWORD')}"
        f"@{os.getenv('DB_HOST')}:{os.getenv('DB_PORT')}/{os.getenv('DB_NAME')}"
    )
    SQLALCHEMY_TRACK_MODIFICATIONS = False
    JWT_SECRET_KEY = "jwt-secret-key90"
    # Tell JWT to store tokens in cookies
    JWT_TOKEN_LOCATION = ["cookies"]
    # Development settings
    JWT_COOKIE_SECURE = False      # True in production (HTTPS)
    JWT_COOKIE_SAMESITE = "Lax"    # "None" if cross-site
    JWT_COOKIE_CSRF_PROTECT = False  # Enable later for production
    JWT_ACCESS_TOKEN_EXPIRES = timedelta(hours=1)
