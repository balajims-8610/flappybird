"""
config.py

Application configuration for:
- Development
- Testing
- Production

Never hardcode secrets.
Always use environment variables.
"""

import os


class BaseConfig:
    """
    Shared settings.
    """

    # Flask
    SECRET_KEY = os.getenv(
        "SECRET_KEY",
        "change-this-secret-key"
    )

    JSON_SORT_KEYS = False

    # SQLAlchemy
    SQLALCHEMY_TRACK_MODIFICATIONS = False

    SQLALCHEMY_ENGINE_OPTIONS = {
        "pool_size": 10,
        "max_overflow": 20,
        "pool_pre_ping": True,
        "pool_recycle": 300,
    }


class DevelopmentConfig(BaseConfig):

    DEBUG = True

    SQLALCHEMY_DATABASE_URI = os.getenv(
        "DATABASE_URL",
        "postgresql://flappy:flappy123@localhost:5432/flappy_db"
    )


class TestingConfig(BaseConfig):

    TESTING = True

    SQLALCHEMY_DATABASE_URI = os.getenv(
        "TEST_DATABASE_URL",
        "postgresql://flappy:flappy123@localhost:5432/flappy_test_db"
    )

    WTF_CSRF_ENABLED = False


class ProductionConfig(BaseConfig):

    DEBUG = False

    SQLALCHEMY_DATABASE_URI = os.getenv(
        "DATABASE_URL"
    )

    if not SQLALCHEMY_DATABASE_URI:
        raise RuntimeError(
            "DATABASE_URL environment variable is required"
        )

    SESSION_COOKIE_SECURE = True
    SESSION_COOKIE_HTTPONLY = True
    SESSION_COOKIE_SAMESITE = "Lax"

    PREFERRED_URL_SCHEME = "https"