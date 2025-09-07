"""Cliente para consumir las APIs públicas del BCRA."""

import asyncio
from typing import List, Optional, Dict, Any
import httpx
from datetime import datetime
import logging

from .config import settings
from .models import (
    ChequeDenunciado, 
    EstadisticaCambiaria, 
    VariableEconomica, 
    Deudor,
    BCRAError,
    APIResponse
)

logger = logging.getLogger(__name__)


class BCRAClient:
    """Cliente para consumir las APIs públicas del BCRA."""
    
    def __init__(self):
        self.base_url = settings.bcra_base_url
        self.timeout = settings.request_timeout
        self.max_connections = settings.max_connections
        
        # Configuración del cliente HTTP
        self.limits = httpx.Limits(
            max_keepalive_connections=self.max_connections,
            max_connections=self.max_connections
        )
        
        self.transport = httpx.AsyncHTTPTransport(
            limits=self.limits,
            retries=3
        )
    
    async def _make_request(
        self, 
        endpoint: str, 
        params: Optional[Dict[str, Any]] = None
    ) -> APIResponse:
        """Realiza una petición HTTP a la API del BCRA."""
        url = f"{self.base_url}{endpoint}"
        
        try:
            async with httpx.AsyncClient(
                transport=self.transport,
                timeout=self.timeout
            ) as client:
                response = await client.get(url, params=params)
                response.raise_for_status()
                
                return APIResponse(
                    success=True,
                    data=response.json(),
                    source="BCRA API"
                )
                
        except httpx.HTTPStatusError as e:
            logger.error(f"Error HTTP {e.response.status_code}: {e.response.text}")
            return APIResponse(
                success=False,
                error=BCRAError(
                    error="HTTP_ERROR",
                    message=f"Error HTTP {e.response.status_code}",
                    status_code=e.response.status_code
                )
            )
        except httpx.RequestError as e:
            logger.error(f"Error de conexión: {str(e)}")
            return APIResponse(
                success=False,
                error=BCRAError(
                    error="CONNECTION_ERROR",
                    message=f"Error de conexión: {str(e)}",
                    status_code=0
                )
            )
        except Exception as e:
            logger.error(f"Error inesperado: {str(e)}")
            return APIResponse(
                success=False,
                error=BCRAError(
                    error="UNKNOWN_ERROR",
                    message=f"Error inesperado: {str(e)}",
                    status_code=0
                )
            )
    
    async def get_cheques_denunciados(self, numero_cheque: str) -> APIResponse:
        """Obtiene información de cheques denunciados."""
        endpoint = f"/cheques/v1.0/denunciados/{numero_cheque}"
        return await self._make_request(endpoint)
    
    async def get_estadisticas_cambiarias(
        self, 
        fecha_desde: Optional[str] = None,
        fecha_hasta: Optional[str] = None
    ) -> APIResponse:
        """Obtiene estadísticas cambiarias."""
        endpoint = "/estadisticas_cambiarias/v1.0"
        params = {}
        
        if fecha_desde:
            params["fecha_desde"] = fecha_desde
        if fecha_hasta:
            params["fecha_hasta"] = fecha_hasta
            
        return await self._make_request(endpoint, params)
    
    async def get_principales_variables(
        self,
        fecha_desde: Optional[str] = None,
        fecha_hasta: Optional[str] = None
    ) -> APIResponse:
        """Obtiene las principales variables económicas."""
        endpoint = "/principales_variables/v1.0"
        params = {}
        
        if fecha_desde:
            params["fecha_desde"] = fecha_desde
        if fecha_hasta:
            params["fecha_hasta"] = fecha_hasta
            
        return await self._make_request(endpoint, params)
    
    async def get_central_deudores(
        self,
        documento: Optional[str] = None,
        fecha_desde: Optional[str] = None,
        fecha_hasta: Optional[str] = None
    ) -> APIResponse:
        """Obtiene información de la central de deudores."""
        endpoint = "/central_deudores/v1.0"
        params = {}
        
        if documento:
            params["documento"] = documento
        if fecha_desde:
            params["fecha_desde"] = fecha_desde
        if fecha_hasta:
            params["fecha_hasta"] = fecha_hasta
            
        return await self._make_request(endpoint, params)
    
    async def get_series_estadisticas(
        self,
        serie: str,
        fecha_desde: Optional[str] = None,
        fecha_hasta: Optional[str] = None
    ) -> APIResponse:
        """Obtiene series estadísticas específicas."""
        endpoint = f"/series/v1.0/{serie}"
        params = {}
        
        if fecha_desde:
            params["fecha_desde"] = fecha_desde
        if fecha_hasta:
            params["fecha_hasta"] = fecha_hasta
            
        return await self._make_request(endpoint, params)
    
    async def get_multiple_series(
        self,
        series: List[str],
        fecha_desde: Optional[str] = None,
        fecha_hasta: Optional[str] = None
    ) -> Dict[str, APIResponse]:
        """Obtiene múltiples series estadísticas de forma concurrente."""
        tasks = []
        
        for serie in series:
            task = self.get_series_estadisticas(serie, fecha_desde, fecha_hasta)
            tasks.append((serie, task))
        
        results = {}
        completed_tasks = await asyncio.gather(*[task for _, task in tasks], return_exceptions=True)
        
        for i, (serie, _) in enumerate(tasks):
            if isinstance(completed_tasks[i], Exception):
                results[serie] = APIResponse(
                    success=False,
                    error=BCRAError(
                        error="TASK_ERROR",
                        message=f"Error procesando serie {serie}: {str(completed_tasks[i])}",
                        status_code=0
                    )
                )
            else:
                results[serie] = completed_tasks[i]
        
        return results


# Instancia global del cliente
bcra_client = BCRAClient()
