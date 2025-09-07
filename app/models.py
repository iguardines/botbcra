"""Modelos de datos para la API."""

from typing import List, Optional, Any, Dict
from pydantic import BaseModel, Field
from datetime import datetime


class BCRAError(BaseModel):
    """Modelo para errores de la API del BCRA."""
    error: str
    message: str
    status_code: int


class ChequeDenunciado(BaseModel):
    """Modelo para cheques denunciados."""
    numero_cheque: str
    fecha_denuncia: Optional[datetime] = None
    estado: Optional[str] = None
    observaciones: Optional[str] = None


class EstadisticaCambiaria(BaseModel):
    """Modelo para estadísticas cambiarias."""
    fecha: datetime
    valor: float
    tipo: str
    descripcion: Optional[str] = None


class VariableEconomica(BaseModel):
    """Modelo para variables económicas."""
    codigo: str
    descripcion: str
    valor: float
    fecha: datetime
    unidad_medida: Optional[str] = None


class Deudor(BaseModel):
    """Modelo para información de deudores."""
    documento: str
    nombre: str
    apellido: str
    fecha_alta: Optional[datetime] = None
    estado: Optional[str] = None


class APIResponse(BaseModel):
    """Modelo genérico para respuestas de la API."""
    success: bool
    data: Optional[Any] = None
    error: Optional[BCRAError] = None
    timestamp: datetime = Field(default_factory=datetime.now)
    source: str = "BCRA API"


class HealthCheck(BaseModel):
    """Modelo para health check."""
    status: str
    timestamp: datetime = Field(default_factory=datetime.now)
    version: str
    uptime: Optional[float] = None


class MultipleSeriesRequest(BaseModel):
    """Modelo para request de múltiples series."""
    series: List[str] = Field(..., description="Lista de códigos de series estadísticas")
    fecha_desde: Optional[str] = Field(None, description="Fecha desde (YYYY-MM-DD)")
    fecha_hasta: Optional[str] = Field(None, description="Fecha hasta (YYYY-MM-DD)")
