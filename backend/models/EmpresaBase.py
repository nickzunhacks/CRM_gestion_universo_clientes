from datetime import date

from sqlalchemy import UniqueConstraint, CheckConstraint
from sqlmodel import Field, SQLModel


class EmpresaBase(SQLModel):
    fecha_registro: date = Field(default_factory=date.today)
    pais_empresa: int = Field(foreign_key='paises.id_pais') # estandarizacion de paises
    tipo_identificacion_empresa: int = Field(foreign_key='tipoidentificacion.id_tipo_identificacion') # estandarizacion de tipo id de empresa
    numero_identificacion_empresa: str = Field(...)
    razon_social: str = Field(...)
    fecha_inicio_operaciones: date | None = Field(default=None)
    numero_matricula: str | None = Field(default=None)
    codigo_ciiu: int | None = Field(default=None, foreign_key='codigociiu.id_codigo_ciiu') # estandarizacion de codigos ciiu con su descripcion
    url_pagina_web: str | None  = Field(default=None)
    direccion_oficina_principal: str | None  = Field(default=None)
    subdivision: int | None = Field(default=None, foreign_key='subdivisiones.id_subdivision') # estandarizacion de subdivisiones que pertenecen a cada pais
    ciudad: int | None = Field(default=None, foreign_key='ciudades.id_ciudad') # estandarizacion de ciudades que pertenecen a cada subidvision
    url_linkedin: str | None = Field(default=None)
    id_casa_matriz: int | None = Field(default=None, foreign_key='empresa.id_empresa')
    es_casa_matriz_global: bool = Field(default=False)
    activo: bool = Field(default=True) # El registro no se borra, solo se desactiva
    observaciones: str | None = Field(default=None)

class Empresa(EmpresaBase, table=True):
    __table_args__ = (
        UniqueConstraint(
            'pais_empresa',
            'tipo_identificacion_empresa',
            'numero_identificacion_empresa',
            name='identificacion_empresa',
        ),
        CheckConstraint(
            "NOT (es_casa_matriz_global AND id_casa_matriz IS NOT NULL)",
            name="casa_matriz_global_no_tiene_matriz",
        ),
        CheckConstraint(
            "id_casa_matriz <> id_empresa",
            name="no_es_su_matriz"
        )
    )
    id_empresa: int | None = Field(default=None, primary_key=True)
