from pydantic import BaseModel


class Destino(BaseModel):
    id: str
    nombre: str
    ubicacion: str
    descripcion: str
    precio: float
