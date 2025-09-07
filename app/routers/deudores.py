"""Router para endpoints de central de deudores."""

from fastapi import APIRouter, HTTPException, Query
from typing import Optional
import logging

from ..bcra_client import bcra_client
from ..models import APIResponse

logger = logging.getLogger(__name__)

router = APIRouter(
    prefix="/deudores",
    tags=["deudores"],
    responses={404: {"description": "Not found"}},
)


@router.get("/central", response_model=APIResponse)
async def get_central_deudores(
    documento: Optional[str] = Query(None, description="Número de documento"),
    fecha_desde: Optional[str] = Query(None, description="Fecha desde (YYYY-MM-DD)"),
    fecha_hasta: Optional[str] = Query(None, description="Fecha hasta (YYYY-MM-DD)"),
    description="Obtiene información de la central de deudores"
):
    """
    Obtiene información de la central de deudores del sistema financiero.
    
    - **documento**: Número de documento a consultar (opcional)
    - **fecha_desde**: Fecha de inicio del período (formato YYYY-MM-DD)
    - **fecha_hasta**: Fecha de fin del período (formato YYYY-MM-DD)
    
    Retorna información sobre deudores del sistema financiero argentino.
    """
    try:
        logger.info(f"Consultando central de deudores - documento: {documento}, desde {fecha_desde} hasta {fecha_hasta}")
        result = await bcra_client.get_central_deudores(documento, fecha_desde, fecha_hasta)
        
        if not result.success:
            raise HTTPException(
                status_code=result.error.status_code if result.error else 500,
                detail=result.error.message if result.error else "Error desconocido"
            )
        
        return result
        
    except HTTPException:
        raise
    except Exception as e:
        logger.error(f"Error inesperado en consulta de deudores: {str(e)}")
        raise HTTPException(status_code=500, detail="Error interno del servidor")
