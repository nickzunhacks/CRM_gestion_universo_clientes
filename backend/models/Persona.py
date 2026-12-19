from sqlalchemy import UniqueConstraint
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
    activo: bool = Field(default = True)

class Persona(PersonaBase, table=True):
    __table_args__ = (
        UniqueConstraint("correo", name="unique_correo"),
    )
    id_persona: int | None = Field(default = None, primary_key=True)