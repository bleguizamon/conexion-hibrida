from pydantic import BaseModel
from typing import Optional

class Empleado(BaseModel):
    id: Optional[str] = None
    soporte: str
    apellido: str
    cargo: str
    correo: str
    departamento: str
    fechaIngreso: str
    idEmpleado: str
    nombre: str
    salario: float
    telefono: float
