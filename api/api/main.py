import config

import uvicorn

from .server import app


def main() -> None:
    uvicorn.run(
        app,
        host=config.UVICORN_HOST,
        port=config.UVICORN_PORT,
    )
