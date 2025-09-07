"""Tests para los routers."""

import pytest
from fastapi.testclient import TestClient
from unittest.mock import patch, AsyncMock
from app.models import APIResponse, BCRAError


class TestChequesRouter:
    """Tests para el router de cheques."""
    
    def test_get_cheques_denunciados_success(self, client: TestClient):
        """Test exitoso de consulta de cheques denunciados."""
        with patch("app.routers.cheques.bcra_client.get_cheques_denunciados") as mock_get:
            mock_get.return_value = APIResponse(
                success=True,
                data={"numero_cheque": "123456", "estado": "denunciado"}
            )
            
            response = client.get("/cheques/denunciados/123456")
            
            assert response.status_code == 200
            data = response.json()
            assert data["success"] is True
            assert data["data"]["numero_cheque"] == "123456"
    
    def test_get_cheques_denunciados_error(self, client: TestClient):
        """Test de error en consulta de cheques denunciados."""
        with patch("app.routers.cheques.bcra_client.get_cheques_denunciados") as mock_get:
            mock_get.return_value = APIResponse(
                success=False,
                error=BCRAError(
                    error="NOT_FOUND",
                    message="Cheque no encontrado",
                    status_code=404
                )
            )
            
            response = client.get("/cheques/denunciados/999999")
            
            assert response.status_code == 404
            data = response.json()
            assert "detail" in data


class TestEstadisticasRouter:
    """Tests para el router de estadísticas."""
    
    def test_get_estadisticas_cambiarias_success(self, client: TestClient):
        """Test exitoso de consulta de estadísticas cambiarias."""
        with patch("app.routers.estadisticas.bcra_client.get_estadisticas_cambiarias") as mock_get:
            mock_get.return_value = APIResponse(
                success=True,
                data={"fecha": "2024-01-01", "valor": 100.0}
            )
            
            response = client.get("/estadisticas/cambiarias")
            
            assert response.status_code == 200
            data = response.json()
            assert data["success"] is True
    
    def test_get_estadisticas_cambiarias_with_dates(self, client: TestClient):
        """Test de consulta con fechas."""
        with patch("app.routers.estadisticas.bcra_client.get_estadisticas_cambiarias") as mock_get:
            mock_get.return_value = APIResponse(success=True, data={})
            
            response = client.get(
                "/estadisticas/cambiarias?fecha_desde=2024-01-01&fecha_hasta=2024-01-31"
            )
            
            assert response.status_code == 200
            mock_get.assert_called_once_with("2024-01-01", "2024-01-31")


class TestVariablesRouter:
    """Tests para el router de variables."""
    
    def test_get_principales_variables_success(self, client: TestClient):
        """Test exitoso de consulta de principales variables."""
        with patch("app.routers.variables.bcra_client.get_principales_variables") as mock_get:
            mock_get.return_value = APIResponse(
                success=True,
                data={"inflacion": 10.5, "tipo_cambio": 1000.0}
            )
            
            response = client.get("/variables/principales")
            
            assert response.status_code == 200
            data = response.json()
            assert data["success"] is True
    
    def test_get_serie_estadistica_success(self, client: TestClient):
        """Test exitoso de consulta de serie estadística."""
        with patch("app.routers.variables.bcra_client.get_series_estadisticas") as mock_get:
            mock_get.return_value = APIResponse(
                success=True,
                data={"serie": "A", "valores": [1, 2, 3]}
            )
            
            response = client.get("/variables/series/A")
            
            assert response.status_code == 200
            data = response.json()
            assert data["success"] is True
    
    def test_get_multiple_series_success(self, client: TestClient):
        """Test exitoso de consulta de múltiples series."""
        with patch("app.routers.variables.bcra_client.get_multiple_series") as mock_get:
            mock_get.return_value = {
                "A": APIResponse(success=True, data={"serie": "A"}),
                "B": APIResponse(success=True, data={"serie": "B"})
            }
            
            response = client.post("/variables/series/multiple", json={"series": ["A", "B"]})
            
            assert response.status_code == 200
            data = response.json()
            assert "A" in data
            assert "B" in data


class TestDeudoresRouter:
    """Tests para el router de deudores."""
    
    def test_get_central_deudores_success(self, client: TestClient):
        """Test exitoso de consulta de central de deudores."""
        with patch("app.routers.deudores.bcra_client.get_central_deudores") as mock_get:
            mock_get.return_value = APIResponse(
                success=True,
                data={"deudores": []}
            )
            
            response = client.get("/deudores/central")
            
            assert response.status_code == 200
            data = response.json()
            assert data["success"] is True
    
    def test_get_central_deudores_with_document(self, client: TestClient):
        """Test de consulta con documento específico."""
        with patch("app.routers.deudores.bcra_client.get_central_deudores") as mock_get:
            mock_get.return_value = APIResponse(success=True, data={})
            
            response = client.get("/deudores/central?documento=12345678")
            
            assert response.status_code == 200
            mock_get.assert_called_once_with("12345678", None, None)
