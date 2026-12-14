from sqlalchemy import UniqueConstraint
from sqlmodel import Field, SQLModel


class CodigoCiiuBase(SQLModel):
    codigo_ciiu: str = Field(...)
    descripcion: str = Field(...)
    id_pais: int = Field(foreign_key="paises.id_pais")
    id_industria: int = Field(foreign_key="industria.id_industria")

class CodigoCiiu(CodigoCiiuBase, table=True):
    __table_args__ = (
        UniqueConstraint("codigo_ciiu", "id_pais", name="unique_id_codigo_ciiu_pais"),
    )
    activo: bool = Field(default=True)
    id_codigo_ciiu: int | None = Field(default=None, primary_key=True)
