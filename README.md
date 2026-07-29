# NEX

Aiogram 3 Telegram bot baseline built with Clean Architecture, async SQLAlchemy 2.0, PostgreSQL, Redis, Alembic, Pydantic Settings, and Loguru.

## Run with Docker

1. Copy `.env.example` to `.env` and set `BOT_TOKEN`.
2. Start the stack:

   ```bash
   docker compose up --build
   ```

The bot container runs `alembic upgrade head` before polling. PostgreSQL and Redis data are persisted in named volumes.

## Local development

Create a virtual environment, install the dependencies, and set local connection URLs in `.env`:

```bash
pip install -r requirements.txt
alembic upgrade head
python main.py
```

Quality checks:

```bash
ruff check .
black --check .
```

## Architecture

`handlers` are Telegram transport adapters: they inject a service, invoke one use case, and render a response. They contain no business or database logic.

`services` implement use cases and depend on repository protocols. `repositories` are the only layer performing database queries and transactions. `infra` contains framework and persistence details; `bootstrap.py` is the sole composition root.

## New migration

```bash
alembic revision --autogenerate -m "describe change"
alembic upgrade head
```
