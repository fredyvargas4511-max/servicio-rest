# Microservicio de Gestión de Vehículos - Renting Colombia

Este proyecto es una implementación práctica de la modernización de servicios para **Renting Colombia**, aplicando el **Patrón Strangler** (Estrangulamiento) para migrar funcionalidades de un sistema monolítico SOAP hacia microservicios REST.

## Tecnologías

- **Python 3.x**
- **FastAPI** (Framework web de alto rendimiento)
- **Uvicorn** (Servidor ASGI)

## Arquitectura

El servicio expone una API RESTful que permite la gestión de estados de los vehículos (Disponible/Alquilado), eliminando la dependencia de protocolos pesados como XML/SOAP y facilitando la interoperabilidad con aplicaciones Frontend modernas.

## Instalación y Uso

1. Crear entorno virtual: `python -m venv .venv`
2. Activar entorno: `.venv\Scripts\activate`
3. Instalar dependencias: `pip install -r requirements.txt`
4. Ejecutar servicio: `uvicorn main:app --reload`

## Documentación

Una vez ejecutado, la documentación interactiva (Swagger) está disponible en: `http://127.0.0.1:8000/docs`
