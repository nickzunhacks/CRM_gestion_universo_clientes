from sqlmodel import Field, SQLModel

class PerfilamientoBase(SQLModel):
    id_plan_comercial: int = Field(foreign_key='plan_comercial.id_plan_comercial')
    id_empresa: int = Field(foreign_key='empresa.id_empresa')

class Perfilamiento(PerfilamientoBase, table=True):
    id_perfilamiento: int | None = Field(default=None, primary_key=True)