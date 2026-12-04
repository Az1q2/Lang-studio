.PHONY: up down run migrate revision

up:
	docker compose up -d

down:
	docker compose down

run:
	uv run uvicorn backend.app.main:app --reload

migrate:
	uv run alembic upgrade head

# Значение явно передаётся при вызове make revision msg="something"
revision:
	uv run alembic revision --autogenerate -m "$(msg)"