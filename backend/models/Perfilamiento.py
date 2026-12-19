from sqlmodel import Field, SQLModel
from sqlalchemy import UniqueConstraint

class PerfilamientoBase(SQLModel):
    id_plan_comercial: int = Field(foreign_key='plancomercial.id_plan_comercial')
    id_empresa: int = Field(foreign_key='empresa.id_empresa')
    activo: bool = Field(default = True)

class Perfilamiento(PerfilamientoBase, table=True):
    __table_args__ = (
        UniqueConstraint('id_plan_comercial', 'id_empresa', name='unique_empresa_por_plan_comercial'),
    )
    id_perfilamiento: int | None = Field(default=None, primary_key=True)