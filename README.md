# BCRA Public APIs Aggregator

Una API que concentra y agrega las APIs públicas del Banco Central de la República Argentina (BCRA) que no requieren autenticación. Desarrollada con FastAPI, manejo concurrente y optimizada para despliegue en Render.

## 🚀 Características

- **Concurrencia**: Manejo asíncrono de múltiples requests simultáneos
- **Agregación**: Concentra múltiples APIs del BCRA en una sola interfaz
- **Documentación**: Documentación automática con Swagger/OpenAPI
- **Tests**: Suite completa de tests unitarios y de integración
- **Despliegue**: Configurado para despliegue automático en Render
- **Monitoreo**: Health checks y métricas de rendimiento
- **Logging**: Sistema de logging estructurado

## 📋 APIs Incluidas

### Cheques Denunciados
- Consulta de cheques denunciados por número
- Estado de cheques en el sistema de denuncias

### Estadísticas Cambiarias
- Datos del mercado cambiario argentino
- Filtros por rango de fechas

### Variables Económicas
- Principales variables económicas del BCRA
- Series estadísticas específicas
- Consulta concurrente de múltiples series

### Central de Deudores
- Información de deudores del sistema financiero
- Consultas por documento específico

## 🛠️ Tecnologías

- **Python 3.12**
- **FastAPI** - Framework web moderno y rápido
- **httpx** - Cliente HTTP asíncrono
- **Pydantic** - Validación de datos
- **pytest** - Framework de testing
- **Uvicorn** - Servidor ASGI

## 📦 Instalación

### Requisitos Previos
- Python 3.12+
- pip

### Instalación Local

1. **Clonar el repositorio**
```bash
git clone <repository-url>
cd botbcra
```

2. **Crear entorno virtual**
```bash
python3.12 -m venv venv
source venv/bin/activate  # En Windows: venv\Scripts\activate
```

3. **Instalar dependencias**
```bash
pip install -r requirements.txt
```

4. **Configurar variables de entorno (opcional)**
```bash
cp env.example .env
# Editar .env con tus configuraciones
```

5. **Ejecutar la aplicación**
```bash
python -m app.main
# O usando uvicorn directamente:
uvicorn app.main:app --reload --host 0.0.0.0 --port 8000
```

## 🚀 Uso

### Iniciar el servidor

```bash
# Desarrollo
uvicorn app.main:app --reload

# Producción
uvicorn app.main:app --host 0.0.0.0 --port 8000
```

### Acceder a la documentación

Una vez iniciado el servidor, puedes acceder a:

- **Swagger UI**: http://localhost:8000/docs
- **ReDoc**: http://localhost:8000/redoc
- **OpenAPI JSON**: http://localhost:8000/openapi.json

### Ejemplos de Uso

#### Consultar cheques denunciados
```bash
curl "http://localhost:8000/cheques/denunciados/123456"
```

#### Obtener estadísticas cambiarias
```bash
curl "http://localhost:8000/estadisticas/cambiarias?fecha_desde=2024-01-01&fecha_hasta=2024-01-31"
```

#### Consultar principales variables
```bash
curl "http://localhost:8000/variables/principales"
```

#### Obtener múltiples series (concurrente)
```bash
curl -X POST "http://localhost:8000/variables/series/multiple" \
  -H "Content-Type: application/json" \
  -d '["A", "B", "C"]'
```

## 🧪 Testing

### Ejecutar todos los tests
```bash
pytest
```

### Ejecutar tests específicos
```bash
# Solo tests unitarios
pytest -m unit

# Solo tests de integración
pytest -m integration

# Tests con verbose output
pytest -v

# Tests con coverage
pytest --cov=app
```

### Estructura de tests
```
tests/
├── conftest.py          # Configuración de pytest
├── test_main.py         # Tests de la aplicación principal
├── test_bcra_client.py  # Tests del cliente BCRA
└── test_routers.py      # Tests de los routers
```

## 📊 Monitoreo

### Health Checks

- **Health Check**: `GET /health/`
- **Readiness Check**: `GET /health/ready`

### Métricas

La API incluye métricas de rendimiento:
- Tiempo de procesamiento por request
- Logs estructurados
- Headers de respuesta con timing

## 🚀 Despliegue en Render

### Configuración Automática

El proyecto incluye `render.yaml` para despliegue automático:

```yaml
services:
  - type: web
    name: bcra-api-aggregator
    env: python
    buildCommand: pip install -r requirements.txt
    startCommand: uvicorn app.main:app --host 0.0.0.0 --port $PORT
    envVars:
      - key: PYTHON_VERSION
        value: 3.12.0
```

### Pasos para Desplegar

1. **Subir a GitHub**
   ```bash
   git add .
   git commit -m "Initial commit"
   git push origin main
   ```

2. **Conectar con Render**
   - Crear cuenta en [Render](https://render.com)
   - Conectar repositorio de GitHub
   - Render detectará automáticamente la configuración

3. **Variables de Entorno (opcional)**
   - Configurar variables en el dashboard de Render
   - Usar el archivo `.env` como referencia

### Configuración Manual

Si prefieres configuración manual:

- **Build Command**: `pip install -r requirements.txt`
- **Start Command**: `uvicorn app.main:app --host 0.0.0.0 --port $PORT`
- **Python Version**: 3.12.0

## 📁 Estructura del Proyecto

```
botbcra/
├── app/
│   ├── __init__.py
│   ├── main.py              # Aplicación principal
│   ├── config.py            # Configuración
│   ├── models.py            # Modelos de datos
│   ├── bcra_client.py       # Cliente para APIs del BCRA
│   └── routers/
│       ├── __init__.py
│       ├── cheques.py       # Router de cheques
│       ├── estadisticas.py  # Router de estadísticas
│       ├── variables.py     # Router de variables
│       ├── deudores.py      # Router de deudores
│       └── health.py        # Router de health checks
├── tests/
│   ├── __init__.py
│   ├── conftest.py          # Configuración de pytest
│   ├── test_main.py         # Tests principales
│   ├── test_bcra_client.py  # Tests del cliente
│   └── test_routers.py      # Tests de routers
├── requirements.txt         # Dependencias
├── pytest.ini             # Configuración de pytest
├── render.yaml            # Configuración de Render
├── env.example            # Variables de entorno de ejemplo
└── README.md              # Este archivo
```

## 🔧 Configuración

### Variables de Entorno

| Variable | Descripción | Valor por Defecto |
|----------|-------------|-------------------|
| `API_TITLE` | Título de la API | "BCRA Public APIs Aggregator" |
| `API_DESCRIPTION` | Descripción de la API | "API que concentra las APIs públicas del BCRA" |
| `API_VERSION` | Versión de la API | "1.0.0" |
| `DEBUG` | Modo debug | False |
| `HOST` | Host del servidor | "0.0.0.0" |
| `PORT` | Puerto del servidor | 8000 |
| `REQUEST_TIMEOUT` | Timeout de requests | 30 |
| `MAX_CONNECTIONS` | Máximo de conexiones | 100 |

### Personalización

Puedes personalizar la API modificando:

- **Configuración**: `app/config.py`
- **Modelos**: `app/models.py`
- **Endpoints**: Archivos en `app/routers/`
- **Cliente BCRA**: `app/bcra_client.py`

## 🤝 Contribución

1. Fork el proyecto
2. Crear una rama para tu feature (`git checkout -b feature/AmazingFeature`)
3. Commit tus cambios (`git commit -m 'Add some AmazingFeature'`)
4. Push a la rama (`git push origin feature/AmazingFeature`)
5. Abrir un Pull Request

## 📝 Licencia

Este proyecto está bajo la Licencia MIT. Ver el archivo `LICENSE` para más detalles.

## 🆘 Soporte

Si tienes problemas o preguntas:

1. Revisa la documentación en `/docs`
2. Verifica los logs de la aplicación
3. Ejecuta los tests para verificar el estado
4. Abre un issue en el repositorio

## 🔄 Changelog

### v1.0.0
- Implementación inicial
- Soporte para APIs públicas del BCRA
- Manejo concurrente de requests
- Documentación automática
- Suite de tests completa
- Configuración para Render

---

**Desarrollado con ❤️ para la comunidad argentina**
