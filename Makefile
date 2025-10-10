SHELL := /bin/bash

.PHONY: up down build backend frontend fmt

up:
	docker compose up -d --build
	docker compose ps

 down:
	docker compose down -v

build:
	docker compose build

backend:
	uvicorn app.main:app --app-dir backend --host 0.0.0.0 --port 8000 --reload

frontend:
	cd frontend && npm install && npm run dev

fmt:
	@echo "No formatters configured yet"
