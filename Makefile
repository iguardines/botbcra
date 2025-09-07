# Makefile para el proyecto BCRA API

.PHONY: help install test run dev clean lint format

help: ## Mostrar ayuda
	@echo "Comandos disponibles:"
	@grep -E '^[a-zA-Z_-]+:.*?## .*$$' $(MAKEFILE_LIST) | sort | awk 'BEGIN {FS = ":.*?## "}; {printf "\033[36m%-20s\033[0m %s\n", $$1, $$2}'

install: ## Instalar dependencias
	pip install -r requirements.txt

install-dev: ## Instalar dependencias de desarrollo
	pip install -r requirements.txt
	pip install pytest-cov black isort flake8

test: ## Ejecutar tests
	pytest

test-cov: ## Ejecutar tests con coverage
	pytest --cov=app --cov-report=html --cov-report=term

test-watch: ## Ejecutar tests en modo watch
	pytest-watch

run: ## Ejecutar la aplicación
	python run.py

dev: ## Ejecutar en modo desarrollo
	uvicorn app.main:app --reload --host 0.0.0.0 --port 8000

lint: ## Ejecutar linter
	flake8 app tests

format: ## Formatear código
	black app tests
	isort app tests

clean: ## Limpiar archivos temporales
	find . -type f -name "*.pyc" -delete
	find . -type d -name "__pycache__" -delete
	find . -type d -name "*.egg-info" -exec rm -rf {} +
	rm -rf build/
	rm -rf dist/
	rm -rf .coverage
	rm -rf htmlcov/
	rm -rf .pytest_cache/

build: ## Construir el proyecto
	python -m build

check: lint test ## Ejecutar todas las verificaciones

docker-build: ## Construir imagen Docker
	docker build -t bcra-api .

docker-run: ## Ejecutar en Docker
	docker run -p 8000:8000 bcra-api

deploy-check: ## Verificar antes del despliegue
	@echo "Verificando configuración para despliegue..."
	@python -c "import app.main; print('✓ Aplicación importa correctamente')"
	@python -c "from app.config import settings; print(f'✓ Configuración cargada: {settings.api_title}')"
	@echo "✓ Verificación completada"
