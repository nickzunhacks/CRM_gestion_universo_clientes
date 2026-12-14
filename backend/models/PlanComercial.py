from datetime import date

from sqlmodel import Field, SQLModel

class PlanComercialBase(SQLModel):
    nombre_plan_comercial: str = Field(...)
    fecha_creacion: date = Field(default_factory=date.today)
    fecha_terminacion: date | None = Field(default = None)
    observaciones: str | None = Field(default = None)

class PlanComercial(PlanComercialBase, table=True):
    id_plan_comercial: int | None = Field(default = None, primary_key=True)