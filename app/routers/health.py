"""Router para endpoints de health check."""

from fastapi import APIRouter
from datetime import datetime
import time
import logging

from ..models import HealthCheck
from ..config import settings

logger = logging.getLogger(__name__)

# Variable para trackear el tiempo de inicio
start_time = time.time()

router = APIRouter(
    prefix="/health",
    tags=["health"],
    responses={404: {"description": "Not found"}},
)


@router.get("/", response_model=HealthCheck)
async def health_check():
    """
    Health check endpoint.
    
    Retorna el estado de la API y información básica del sistema.
    """
    try:
        uptime = time.time() - start_time
        
        return HealthCheck(
            status="healthy",
            version=settings.api_version,
            uptime=uptime
        )
        
    except Exception as e:
        logger.error(f"Error en health check: {str(e)}")
        return HealthCheck(
            status="unhealthy",
            version=settings.api_version,
            uptime=time.time() - start_time
        )


@router.get("/ready", response_model=HealthCheck)
async def readiness_check():
    """
    Readiness check endpoint.
    
    Verifica si la API está lista para recibir tráfico.
    """
    try:
        # Aquí podrías agregar verificaciones adicionales como:
        # - Conexión a base de datos
        # - Verificación de dependencias externas
        # - etc.
        
        uptime = time.time() - start_time
        
        return HealthCheck(
            status="ready",
            version=settings.api_version,
            uptime=uptime
        )
        
    except Exception as e:
        logger.error(f"Error en readiness check: {str(e)}")
        return HealthCheck(
            status="not_ready",
            version=settings.api_version,
            uptime=time.time() - start_time
        )
