# Telegram Shop Engine

A modular and reusable Telegram e-commerce bot built with Python, Aiogram 3, PostgreSQL, and SQLAlchemy.

## Overview

Telegram Shop Engine is a portfolio project designed to provide a reusable foundation for small and medium-sized online stores operating through Telegram.

The initial demonstration store is **Lumière Beauty**, a cosmetics and beauty products shop.

The architecture is designed to be adaptable to other product categories, including clothing, accessories, and digital products.

## Technology Stack

- Python 3.12
- Aiogram 3
- PostgreSQL 16
- SQLAlchemy 2 (Async)
- asyncpg
- Alembic
- Pydantic Settings
- Docker and Docker Compose
- Pytest
- Ruff

## Planned Features

- Product catalog and categories
- Product search and details
- Shopping cart
- Order creation and management
- Inventory management
- Sandbox payment integration
- Order tracking
- Discount codes
- Customer order history
- Sales reports
- Telegram-based admin tools

## Project Structure

```text
telegram-shop-engine/
├── app/
│   ├── bot/
│   ├── core/
│   ├── database/
│   ├── models/
│   ├── schemas/
│   ├── services/
│   └── repositories/
├── migrations/
├── tests/
├── scripts/
├── docs/
├── .env.example
├── .gitignore
├── Dockerfile
├── docker-compose.yml
├── requirements.txt
├── pytest.ini
├── pyproject.toml
└── README.md
```

## Local Development Setup

### 1. Clone the repository

```bash
git clone https://github.com/CFG123123/telegram-shop-engine.git
cd telegram-shop-engine
```

### 2. Create a virtual environment

```bash
python3.12 -m venv .venv
source .venv/bin/activate
```

### 3. Install dependencies

```bash
pip install -r requirements.txt
```

### 4. Configure environment variables

Copy `.env.example` to `.env` and update the values.

```bash
cp .env.example .env
```

Never commit your `.env` file or expose your bot token and database password.

### 5. Start PostgreSQL

```bash
docker compose up -d
```

### 6. Run tests

```bash
pytest
```

### 7. Check code quality

```bash
ruff check .
ruff format --check .
```

## Project Status

**Phase 0 — Development Environment and Infrastructure**

- [x] Python environment
- [x] Project structure
- [x] Dependency installation
- [x] Docker Compose configuration
- [x] PostgreSQL connectivity
- [x] SQLAlchemy async connection
- [x] Alembic initialization
- [x] Initial automated tests
- [x] Ruff configuration

The project is under active development. Features listed above are planned and will be implemented incrementally.

## License

License to be determined.
