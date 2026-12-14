from sqlmodel import Field, SQLModel
from enum import Enum

class Rol(str, Enum):
    ANALISTA_COORPORATIVO = "ANALISTA_COORPORATIVO"
    COMERCIAL = "COMERCIAL"
    ADMINISTRADOR = "ADMINISTRADOR"

class PersonaBase(SQLModel):
    nombre: str = Field(...)
    correo: str = Field(...)
    clave : str = Field(...)
    rol: Rol = Field(...)

class Persona(PersonaBase, table=True):
    id_persona: int | None = Field(default = None, primary_key=True)