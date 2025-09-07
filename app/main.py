"""Aplicación principal de la API del BCRA."""

import logging
from contextlib import asynccontextmanager
from fastapi import FastAPI, Request
from fastapi.middleware.cors import CORSMiddleware
from fastapi.responses import JSONResponse
import time

from .config import settings
from .routers import cheques, estadisticas, variables, deudores, health

# Configuración de logging
logging.basicConfig(
    level=logging.INFO,
    format="%(asctime)s - %(name)s - %(levelname)s - %(message)s"
)
logger = logging.getLogger(__name__)


@asynccontextmanager
async def lifespan(app: FastAPI):
    """Gestión del ciclo de vida de la aplicación."""
    # Startup
    logger.info("Iniciando API del BCRA...")
    yield
    # Shutdown
    logger.info("Cerrando API del BCRA...")


# Creación de la aplicación FastAPI
app = FastAPI(
    title=settings.api_title,
    description=settings.api_description,
    version=settings.api_version,
    debug=settings.debug,
    lifespan=lifespan,
    docs_url="/docs",
    redoc_url="/redoc",
    openapi_url="/openapi.json"
)

# Configuración de CORS
app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],  # En producción, especificar dominios específicos
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)


# Middleware para logging de requests
@app.middleware("http")
async def log_requests(request: Request, call_next):
    """Middleware para logging de requests."""
    start_time = time.time()
    
    # Log del request
    logger.info(f"Request: {request.method} {request.url}")
    
    # Procesar request
    response = await call_next(request)
    
    # Calcular tiempo de procesamiento
    process_time = time.time() - start_time
    
    # Log de la respuesta
    logger.info(
        f"Response: {response.status_code} - "
        f"Process time: {process_time:.4f}s"
    )
    
    # Agregar header con tiempo de procesamiento
    response.headers["X-Process-Time"] = str(process_time)
    
    return response


# Middleware para manejo de errores
@app.exception_handler(Exception)
async def global_exception_handler(request: Request, exc: Exception):
    """Manejador global de excepciones."""
    logger.error(f"Error no manejado: {str(exc)}")
    return JSONResponse(
        status_code=500,
        content={
            "success": False,
            "error": {
                "error": "INTERNAL_SERVER_ERROR",
                "message": "Error interno del servidor",
                "status_code": 500
            },
            "timestamp": time.time()
        }
    )


# Inclusión de routers
app.include_router(health.router)
app.include_router(cheques.router)
app.include_router(estadisticas.router)
app.include_router(variables.router)
app.include_router(deudores.router)


# Endpoint raíz
@app.get("/", tags=["root"])
async def root():
    """
    Endpoint raíz de la API.
    
    Retorna información básica sobre la API y enlaces a la documentación.
    """
    return {
        "message": "API del BCRA - Concentrador de APIs Públicas",
        "version": settings.api_version,
        "description": settings.api_description,
        "documentation": {
            "swagger": "/docs",
            "redoc": "/redoc",
            "openapi": "/openapi.json"
        },
        "endpoints": {
            "health": "/health/",
            "cheques": "/cheques/",
            "estadisticas": "/estadisticas/",
            "variables": "/variables/",
            "deudores": "/deudores/"
        }
    }


if __name__ == "__main__":
    import uvicorn
    uvicorn.run(
        "app.main:app",
        host=settings.host,
        port=settings.port,
        reload=settings.debug,
        log_level="info"
    )
