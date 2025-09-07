"""Router para endpoints de cheques denunciados."""

from fastapi import APIRouter, HTTPException, Query
from typing import Optional
import logging

from ..bcra_client import bcra_client
from ..models import APIResponse

logger = logging.getLogger(__name__)

router = APIRouter(
    prefix="/cheques",
    tags=["cheques"],
    responses={404: {"description": "Not found"}},
)


@router.get("/denunciados/{numero_cheque}", response_model=APIResponse)
async def get_cheques_denunciados(
    numero_cheque: str,
    description="Obtiene información de cheques denunciados por número de cheque"
):
    """
    Obtiene información de cheques denunciados.
    
    - **numero_cheque**: Número del cheque a consultar
    
    Retorna información sobre el estado del cheque en el sistema de denuncias del BCRA.
    """
    try:
        logger.info(f"Consultando cheque denunciado: {numero_cheque}")
        result = await bcra_client.get_cheques_denunciados(numero_cheque)
        
        if not result.success:
            raise HTTPException(
                status_code=result.error.status_code if result.error else 500,
                detail=result.error.message if result.error else "Error desconocido"
            )
        
        return result
        
    except HTTPException:
        raise
    except Exception as e:
        logger.error(f"Error inesperado en consulta de cheques: {str(e)}")
        raise HTTPException(status_code=500, detail="Error interno del servidor")
