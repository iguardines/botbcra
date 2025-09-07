"""Router para endpoints de variables económicas."""

from fastapi import APIRouter, HTTPException, Query
from typing import Optional, List
import logging

from ..bcra_client import bcra_client
from ..models import APIResponse, MultipleSeriesRequest

logger = logging.getLogger(__name__)

router = APIRouter(
    prefix="/variables",
    tags=["variables"],
    responses={404: {"description": "Not found"}},
)


@router.get("/principales", response_model=APIResponse)
async def get_principales_variables(
    fecha_desde: Optional[str] = Query(None, description="Fecha desde (YYYY-MM-DD)"),
    fecha_hasta: Optional[str] = Query(None, description="Fecha hasta (YYYY-MM-DD)"),
    description="Obtiene las principales variables económicas"
):
    """
    Obtiene las principales variables económicas del BCRA.
    
    - **fecha_desde**: Fecha de inicio del período (formato YYYY-MM-DD)
    - **fecha_hasta**: Fecha de fin del período (formato YYYY-MM-DD)
    
    Retorna las principales variables económicas como inflación, tipo de cambio, etc.
    """
    try:
        logger.info(f"Consultando principales variables desde {fecha_desde} hasta {fecha_hasta}")
        result = await bcra_client.get_principales_variables(fecha_desde, fecha_hasta)
        
        if not result.success:
            raise HTTPException(
                status_code=result.error.status_code if result.error else 500,
                detail=result.error.message if result.error else "Error desconocido"
            )
        
        return result
        
    except HTTPException:
        raise
    except Exception as e:
        logger.error(f"Error inesperado en consulta de variables: {str(e)}")
        raise HTTPException(status_code=500, detail="Error interno del servidor")


@router.get("/series/{serie}", response_model=APIResponse)
async def get_serie_estadistica(
    serie: str,
    fecha_desde: Optional[str] = Query(None, description="Fecha desde (YYYY-MM-DD)"),
    fecha_hasta: Optional[str] = Query(None, description="Fecha hasta (YYYY-MM-DD)"),
    description="Obtiene una serie estadística específica"
):
    """
    Obtiene una serie estadística específica del BCRA.
    
    - **serie**: Código de la serie estadística
    - **fecha_desde**: Fecha de inicio del período (formato YYYY-MM-DD)
    - **fecha_hasta**: Fecha de fin del período (formato YYYY-MM-DD)
    
    Retorna los datos de la serie estadística especificada.
    """
    try:
        logger.info(f"Consultando serie {serie} desde {fecha_desde} hasta {fecha_hasta}")
        result = await bcra_client.get_series_estadisticas(serie, fecha_desde, fecha_hasta)
        
        if not result.success:
            raise HTTPException(
                status_code=result.error.status_code if result.error else 500,
                detail=result.error.message if result.error else "Error desconocido"
            )
        
        return result
        
    except HTTPException:
        raise
    except Exception as e:
        logger.error(f"Error inesperado en consulta de serie: {str(e)}")
        raise HTTPException(status_code=500, detail="Error interno del servidor")


@router.post("/series/multiple", response_model=dict)
async def get_multiple_series(
    request: MultipleSeriesRequest,
    description="Obtiene múltiples series estadísticas de forma concurrente"
):
    """
    Obtiene múltiples series estadísticas de forma concurrente.
    
    - **series**: Lista de códigos de series estadísticas
    - **fecha_desde**: Fecha de inicio del período (formato YYYY-MM-DD)
    - **fecha_hasta**: Fecha de fin del período (formato YYYY-MM-DD)
    
    Retorna un diccionario con los resultados de todas las series consultadas.
    """
    try:
        logger.info(f"Consultando múltiples series: {request.series} desde {request.fecha_desde} hasta {request.fecha_hasta}")
        results = await bcra_client.get_multiple_series(request.series, request.fecha_desde, request.fecha_hasta)
        
        return results
        
    except Exception as e:
        logger.error(f"Error inesperado en consulta de múltiples series: {str(e)}")
        raise HTTPException(status_code=500, detail="Error interno del servidor")
