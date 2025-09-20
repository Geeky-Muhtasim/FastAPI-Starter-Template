import os

class Settings:
    PROJECT_NAME: str = "SOLID FastAPI Backend"
    VERSION: str = "1.0.0"
    DATABASE_URL: str = os.getenv("DATABASE_URL", "sqlite:///./test.db")

settings = Settings()
