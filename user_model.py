"""
En esta clase se define el modelo para 
crear usuarios
"""
from typing import List, Optional
from uuid import UUID, uuid4
from enum import Enum
from pydantic import BaseModel

class Genero (str, Enum):
    """Se define rol de genero del usuario"""
    FEMENINO = "femenino"
    MASCULINO = "masculino"
    OTRO = "otro"

class Role (str, Enum):
    """Define posibles roles de usuario en el sistema"""
    ADMIN = "admin"
    USER = "user"
    INVITADO = "invitado"

class Usuario (BaseModel):
    """Se crea clase usuario para definir la estructura"""
    id: Optional[UUID]=uuid4()
    nombre: str
    apellidos: str
    genero: Genero
    roles: List[Role]

class UpdateUser (BaseModel):
    """Modelo para actualizar datos de usuario"""
    nombre: Optional[str]
    apellidos: Optional[str]
    roles: Optional[List[Role]]
