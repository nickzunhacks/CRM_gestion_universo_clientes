from sqlmodel import Field, SQLModel


class PaisTipoIdentificacion(SQLModel, table=True):
    id_pais: int = Field(foreign_key='paises.id_pais')
    id_tipo_identificacion: int = Field(foreign_key="tipoidentificacion.id_tipo_identificacion")
    PRIMARY_KEY = ("id_pais", "id_tipo_identificacion")
    activo: bool = Field(default=True)
