"""Tests para la aplicación principal."""

import pytest
from fastapi.testclient import TestClient
from app.main import app


def test_root_endpoint(client: TestClient):
    """Test del endpoint raíz."""
    response = client.get("/")
    assert response.status_code == 200
    
    data = response.json()
    assert "message" in data
    assert "version" in data
    assert "documentation" in data
    assert "endpoints" in data


def test_health_check(client: TestClient):
    """Test del health check."""
    response = client.get("/health/")
    assert response.status_code == 200
    
    data = response.json()
    assert data["status"] == "healthy"
    assert "version" in data
    assert "uptime" in data


def test_readiness_check(client: TestClient):
    """Test del readiness check."""
    response = client.get("/health/ready")
    assert response.status_code == 200
    
    data = response.json()
    assert data["status"] == "ready"
    assert "version" in data
    assert "uptime" in data


def test_docs_endpoint(client: TestClient):
    """Test de que la documentación esté disponible."""
    response = client.get("/docs")
    assert response.status_code == 200


def test_openapi_endpoint(client: TestClient):
    """Test del endpoint OpenAPI."""
    response = client.get("/openapi.json")
    assert response.status_code == 200
    
    data = response.json()
    assert "openapi" in data
    assert "info" in data
    assert data["info"]["title"] == "BCRA Public APIs Aggregator"
