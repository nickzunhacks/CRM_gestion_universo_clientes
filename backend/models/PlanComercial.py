from datetime import date

from sqlalchemy import UniqueConstraint
from sqlalchemy.sql.coercions import name
from sqlmodel import Field, SQLModel

class PlanComercialBase(SQLModel):
    nombre_plan_comercial: str = Field(...)
    fecha_creacion: date = Field(default_factory=date.today)
    fecha_terminacion: date | None = Field(default = None)
    observaciones: str | None = Field(default = None)
    id_comercial: int = Field(foreign_key="persona.id_persona")
    id_analista_coorporativo: int = Field(foreign_key="persona.id_persona")
    activo: bool = Field(default = True)

class PlanComercial(PlanComercialBase, table=True):
    __table_args__ = (
        UniqueConstraint('nombre_plan_comercial', name = "unique_name_plan_comercial"),
    )
    id_plan_comercial: int | None = Field(default = None, primary_key=True)