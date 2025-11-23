.PHONY: help install install-dev lint format test run redis-up redis-down clean

help:
	@echo "Smart Home Assistant - Comandos disponibles"
	@echo "=============================================="
	@echo "make install          - Instalar dependencias"
	@echo "make install-dev      - Instalar con dependencias de desarrollo"
	@echo "make lint             - Verificar código con ruff"
	@echo "make format           - Formatear código con black"
	@echo "make test             - Ejecutar tests"
	@echo "make test-cov         - Ejecutar tests con cobertura"
	@echo "make run              - Ejecutar el asistente"
	@echo "make redis-up         - Iniciar Redis con Docker"
	@echo "make redis-down       - Parar Redis"
	@echo "make clean            - Limpiar archivos temporales"

install:
	pip install -e .

install-dev:
	pip install -e ".[dev]"

lint:
	ruff check scripts tests

format:
	black scripts tests

test:
	pytest tests/ -v

test-cov:
	pytest tests/ --cov=scripts --cov-report=html

run:
	python -m scripts.cli.main

redis-up:
	docker run -d -p 6379:6379 --name smart-assistant-redis redis:latest
	@echo "Redis iniciado en puerto 6379"

redis-down:
	docker stop smart-assistant-redis || true
	docker rm smart-assistant-redis || true
	@echo "Redis parado"

clean:
	find . -type f -name '*.pyc' -delete
	find . -type d -name '__pycache__' -exec rm -rf {} + 2>/dev/null || true
	find . -type d -name '.pytest_cache' -exec rm -rf {} + 2>/dev/null || true
	find . -type d -name '.coverage' -exec rm -rf {} + 2>/dev/null || true
	find . -type d -name 'htmlcov' -exec rm -rf {} + 2>/dev/null || true
	@echo "Archivos temporales eliminados"
