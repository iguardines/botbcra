"""Configuración de la aplicación."""

import os
from typing import Optional
from pydantic_settings import BaseSettings


class Settings(BaseSettings):
    """Configuración de la aplicación."""
    
    # Configuración de la API
    api_title: str = "BCRA Public APIs Aggregator"
    api_description: str = "API que concentra las APIs públicas del BCRA"
    api_version: str = "1.0.0"
    debug: bool = False
    
    # Configuración del servidor
    host: str = "0.0.0.0"
    port: int = 8000
    
    # Timeouts para requests HTTP
    request_timeout: int = 30
    max_connections: int = 100
    
    # URLs base de las APIs del BCRA
    bcra_base_url: str = "https://api.bcra.gob.ar"
    
    class Config:
        env_file = ".env"
        case_sensitive = False


# Instancia global de configuración
settings = Settings()
