from sqlalchemy import UniqueConstraint
from sqlmodel import Field, SQLModel


class IndustriaBase(SQLModel):
    nombre_industria: str = Field(...)

class Industria(IndustriaBase, table=True):
    __table_args__ = (
        UniqueConstraint(
            'nombre_industria',
            name='nombre_industria'
        ),
    )
    activo: bool = Field(default=True)
    id_industria: int | None = Field(default=None, primary_key=True)