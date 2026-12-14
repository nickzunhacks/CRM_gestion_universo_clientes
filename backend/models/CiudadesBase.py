from sqlalchemy import UniqueConstraint
from sqlmodel import Field, SQLModel


class CiudadesBase(SQLModel):
    nombre_ciudad: str = Field(...)
    id_subdivision: int = Field(foreign_key='subdivisiones.id_subdivision')

class Ciudades(CiudadesBase, table=True):
    __table_args__ = (
        UniqueConstraint('nombre_ciudad', name='uniq_nombre_ciudad'),
    )
    activo: bool = Field(default=True)
    id_ciudad: int | None = Field(default=None, primary_key=True)