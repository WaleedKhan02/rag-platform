.PHONY: help install dev up up-llm down logs test lint fmt ps clean

help:
	@grep -E '^[a-zA-Z_-]+:.*?## .*$$' $(MAKEFILE_LIST) | awk 'BEGIN {FS = ":.*?## "}; {printf "  %-12s %s\n", $$1, $$2}'

install: ## Install deps (editable + dev)
	uv pip install -e ".[dev]"

dev: ## Run API locally (no docker)
	uvicorn rag.api.main:app --host 0.0.0.0 --port 8000 --reload

up: ## Start qdrant + api via compose
	docker compose -f deploy/compose/docker-compose.yml up -d --build

up-llm: ## Start qdrant + api + ollama
	docker compose -f deploy/compose/docker-compose.yml --profile llm up -d --build

down: ## Stop all services
	docker compose -f deploy/compose/docker-compose.yml down

logs: ## Tail API logs
	docker compose -f deploy/compose/docker-compose.yml logs -f api

ps: ## Show running services
	docker compose -f deploy/compose/docker-compose.yml ps

test: ## Run tests
	pytest -q

lint: ## Lint
	ruff check src tests

fmt: ## Format
	ruff format src tests

clean: ## Remove containers + volumes (DESTRUCTIVE)
	docker compose -f deploy/compose/docker-compose.yml down -v
