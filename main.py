from fastapi import FastAPI, HTTPException
from pydantic import BaseModel
from typing import List
from enum import Enum

# 1. Definimos los estados permitidos
class EstadoVehiculo(str, Enum):
    disponible = "disponible"
    alquilado = "alquilado"

app = FastAPI(
    title="Renting Colombia - Modernización Cloud",
    description="Microservicio REST con estados de negocio (Disponible/Alquilado)",
    version="1.1.0"
)

class Vehiculo(BaseModel):
    id: int
    placa: str
    modelo: str
    marca: str
    estado: EstadoVehiculo # Ahora usamos el Enum en lugar de bool

# Base de datos actualizada con los nuevos términos
db_vehiculos = [
    {"id": 1, "placa": "FVM-123", "modelo": "2024", "marca": "Renault Logan", "estado": EstadoVehiculo.disponible},
    {"id": 2, "placa": "GJK-456", "modelo": "2023", "marca": "Toyota Corolla", "estado": EstadoVehiculo.alquilado},
    {"id": 3, "placa": "HTR-789", "modelo": "2022", "marca": "Mazda 3", "estado": EstadoVehiculo.disponible},
    {"id": 4, "placa": "KLO-012", "modelo": "2024", "marca": "Chevrolet Silverado", "estado": EstadoVehiculo.disponible},
    {"id": 5, "placa": "BVC-345", "modelo": "2021", "marca": "Nissan Sentra", "estado": EstadoVehiculo.alquilado},
    {"id": 6, "placa": "ZXC-678", "modelo": "2023", "marca": "Suzuki Swift", "estado": EstadoVehiculo.disponible},
]

@app.get("/vehiculos", response_model=List[Vehiculo], tags=["Consultas"])
def obtener_todos_los_vehiculos():
    return db_vehiculos

@app.patch("/vehiculos/{vehiculo_id}/estado", tags=["Operaciones"])
def actualizar_estado(vehiculo_id: int, nuevo_estado: EstadoVehiculo):
    """
    Cambia el estado del vehículo usando etiquetas de negocio.
    """
    for v in db_vehiculos:
        if v["id"] == vehiculo_id:
            v["estado"] = nuevo_estado
            mensaje = f"Gestión exitosa: El vehículo {v['marca']} ({v['placa']}) ahora está {nuevo_estado.value}."
            
            return {
                "status": "actualizado",
                "mensaje": mensaje,
                "datos_actualizados": v
            }
    
    raise HTTPException(status_code=404, detail="Vehículo no encontrado")