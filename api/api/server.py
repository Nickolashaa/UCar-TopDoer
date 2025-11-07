from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware

from .routers import get_routers


app = FastAPI()
app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=True,
    allow_methods=["GET", "POST"],
    allow_headers=["*"],
)
app.include_router(get_routers())
