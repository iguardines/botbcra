"""Configuración de pytest."""

import pytest
import asyncio
from httpx import AsyncClient
from fastapi.testclient import TestClient

from app.main import app
from app.bcra_client import BCRAClient


@pytest.fixture(scope="session")
def event_loop():
    """Crear un event loop para toda la sesión de tests."""
    loop = asyncio.get_event_loop_policy().new_event_loop()
    yield loop
    loop.close()


@pytest.fixture
def client():
    """Cliente de test síncrono."""
    return TestClient(app)


@pytest.fixture
async def async_client():
    """Cliente de test asíncrono."""
    async with AsyncClient(app=app, base_url="http://test") as ac:
        yield ac


@pytest.fixture
def bcra_client():
    """Cliente del BCRA para tests."""
    return BCRAClient()


@pytest.fixture
def mock_bcra_response():
    """Respuesta mock del BCRA."""
    return {
        "success": True,
        "data": {
            "fecha": "2024-01-01",
            "valor": 100.0,
            "descripcion": "Test data"
        },
        "timestamp": "2024-01-01T00:00:00Z",
        "source": "BCRA API"
    }
