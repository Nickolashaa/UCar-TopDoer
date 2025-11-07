import os


# DATABASE
POSTGRES_HOST: str = os.getenv("POSTGRES_HOST", "")
POSTGRES_PORT: str = os.getenv("POSTGRES_PORT", "")
POSTGRES_DB: str = os.getenv("POSTGRES_DB", "")
POSTGRES_USER: str = os.getenv("POSTGRES_USER", "")
POSTGRES_PASSWORD: str = os.getenv("POSTGRES_PASSWORD", "")
