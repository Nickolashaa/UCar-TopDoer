FROM python:3.13-alpine

ENV PYTHONUNBUFFERED=1 \
    PYTHONDONTWRITEBYTECODE=1

WORKDIR /usr/local/app/


RUN pip install uv

COPY api/pyproject.toml api/uv.lock ./
COPY database ../database/


RUN uv pip install --system .

COPY api/ .
RUN python -m mypy --color --pretty . && \
    python -m flake8 . && \
    python -m black --check --diff --color .

COPY api/entrypoint.sh /entrypoint.sh
RUN dos2unix /entrypoint.sh 2>/dev/null || sed -i 's/\r$//' /entrypoint.sh && \
    chmod +x /entrypoint.sh

ENTRYPOINT ["/entrypoint.sh"]
