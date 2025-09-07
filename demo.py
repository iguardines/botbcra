#!/usr/bin/env python3
"""Script de demostración de la API del BCRA."""

import asyncio
import httpx
import json
from datetime import datetime, timedelta


async def demo_api():
    """Demostración de la API del BCRA."""
    base_url = "http://localhost:8000"
    
    print("🚀 Demostración de la API del BCRA")
    print("=" * 50)
    
    async with httpx.AsyncClient() as client:
        # 1. Health Check
        print("\n1. Health Check")
        print("-" * 20)
        try:
            response = await client.get(f"{base_url}/health/")
            print(f"Status: {response.status_code}")
            print(f"Response: {response.json()}")
        except Exception as e:
            print(f"Error: {e}")
        
        # 2. Información de la API
        print("\n2. Información de la API")
        print("-" * 25)
        try:
            response = await client.get(f"{base_url}/")
            print(f"Status: {response.status_code}")
            data = response.json()
            print(f"Título: {data['message']}")
            print(f"Versión: {data['version']}")
            print(f"Endpoints disponibles: {list(data['endpoints'].keys())}")
        except Exception as e:
            print(f"Error: {e}")
        
        # 3. Documentación
        print("\n3. Documentación")
        print("-" * 15)
        print(f"Swagger UI: {base_url}/docs")
        print(f"ReDoc: {base_url}/redoc")
        
        # 4. Ejemplo de consulta de cheques denunciados
        print("\n4. Consulta de Cheques Denunciados")
        print("-" * 35)
        try:
            response = await client.get(f"{base_url}/cheques/denunciados/123456")
            print(f"Status: {response.status_code}")
            if response.status_code == 200:
                print("✓ Endpoint funcionando")
            else:
                print(f"Response: {response.text}")
        except Exception as e:
            print(f"Error: {e}")
        
        # 5. Ejemplo de consulta de estadísticas cambiarias
        print("\n5. Estadísticas Cambiarias")
        print("-" * 25)
        try:
            fecha_hasta = datetime.now().strftime("%Y-%m-%d")
            fecha_desde = (datetime.now() - timedelta(days=30)).strftime("%Y-%m-%d")
            
            response = await client.get(
                f"{base_url}/estadisticas/cambiarias",
                params={
                    "fecha_desde": fecha_desde,
                    "fecha_hasta": fecha_hasta
                }
            )
            print(f"Status: {response.status_code}")
            if response.status_code == 200:
                print("✓ Endpoint funcionando")
            else:
                print(f"Response: {response.text}")
        except Exception as e:
            print(f"Error: {e}")
        
        # 6. Ejemplo de consulta de variables principales
        print("\n6. Variables Principales")
        print("-" * 22)
        try:
            response = await client.get(f"{base_url}/variables/principales")
            print(f"Status: {response.status_code}")
            if response.status_code == 200:
                print("✓ Endpoint funcionando")
            else:
                print(f"Response: {response.text}")
        except Exception as e:
            print(f"Error: {e}")
        
        # 7. Ejemplo de consulta de múltiples series
        print("\n7. Múltiples Series (Concurrente)")
        print("-" * 35)
        try:
            response = await client.post(
                f"{base_url}/variables/series/multiple",
                json={
                    "series": ["A", "B", "C"],
                    "fecha_desde": fecha_desde,
                    "fecha_hasta": fecha_hasta
                }
            )
            print(f"Status: {response.status_code}")
            if response.status_code == 200:
                print("✓ Endpoint funcionando")
                data = response.json()
                print(f"Series consultadas: {list(data.keys())}")
            else:
                print(f"Response: {response.text}")
        except Exception as e:
            print(f"Error: {e}")
        
        # 8. Ejemplo de consulta de central de deudores
        print("\n8. Central de Deudores")
        print("-" * 20)
        try:
            response = await client.get(f"{base_url}/deudores/central")
            print(f"Status: {response.status_code}")
            if response.status_code == 200:
                print("✓ Endpoint funcionando")
            else:
                print(f"Response: {response.text}")
        except Exception as e:
            print(f"Error: {e}")
    
    print("\n" + "=" * 50)
    print("✅ Demostración completada")
    print("\nPara usar la API:")
    print("1. Ejecuta: uvicorn app.main:app --reload")
    print("2. Visita: http://localhost:8000/docs")
    print("3. Usa los endpoints disponibles")


if __name__ == "__main__":
    asyncio.run(demo_api())
