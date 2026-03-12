.PHONY: up down web api test-api migrate

up:
	docker compose up --build

down:
	docker compose down

web:
	npm run dev:web

api:
	cd apps/api && uvicorn app.main:app --reload

test-api:
	cd apps/api && pytest

migrate:
	cd apps/api && alembic upgrade head
