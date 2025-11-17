FROM python:3.11-slim

WORKDIR /app
ENV PYTHONUNBUFFERED=1 \
    PIP_NO_CACHE_DIR=1

RUN pip install --no-cache-dir poetry==1.8.3

COPY ai-engine/pyproject.toml /app/
RUN poetry install --no-interaction --no-ansi

COPY ai-engine/app /app/app

CMD ["poetry", "run", "uvicorn", "app.main:app", "--host", "0.0.0.0", "--port", "8001"]
