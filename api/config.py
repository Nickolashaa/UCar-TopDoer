import os


UVICORN_PORT: int = int(os.getenv("UVICORN_PORT", 8000))
UVICORN_HOST: str = os.getenv("UVICORN_HOST", "0.0.0.0")
