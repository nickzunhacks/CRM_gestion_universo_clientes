from sqlalchemy.exc import IntegrityError
from sqlmodel import Session

from backend.db.operaciones_genericas import (
    borrar_uno,
    buscar_uno,
    crear_con_foreign,
    mostrar_borrados,
    mostrar_todos,
    restaurar_registro,
)
from backend.ErrorHander import DatosRepetidos, NoExiteForanea
from backend.models.EmpresaBase import EmpresaBase, Empresa
from backend.models.PaisesBase import Paises
from backend.models.TipoIdentificacionBase import TipoIdentificacion
from backend.models.CodigoCiiuBase import CodigoCiiu
from backend.models.SubdivisionesBase import Subdivisiones
from backend.models.CiudadesBase import Ciudades

# operaciones post

async def crear_empresa(empresa: EmpresaBase, session: Session) -> Empresa | None:
    try:
        casa_matriz = empresa.id_casa_matriz
        if casa_matriz:
            if not ( await mostrar_una_empresa(casa_matriz, session) ):
                raise NoExiteForanea(valor=casa_matriz, foranea="id_casa_matriz")
        return await crear_con_foreign(Empresa,
                                       {
                                           "id_pais":Paises,
                                           "id_tipo_identificacion":TipoIdentificacion,
                                           "id_codigo_ciiu":CodigoCiiu,
                                           "id_subdivision":Subdivisiones,
                                           "id_ciudad":Ciudades,
                                       },
                                       empresa,
                                       session)
    except IntegrityError:
        raise DatosRepetidos([empresa.id_pais, empresa.id_tipo_identificacion, empresa.numero_identificacion_empresa])

# operaciones get

async def mostrar_una_empresa(id: int, session: Session) -> Empresa | None:
    return await buscar_uno(Empresa, id, session)

async def mostrar_empresas(session: Session) -> Empresa | None:
    return await mostrar_todos(Empresa, session)

async def mostrar_empresas_borradas(session: Session) -> Empresa | None:
    return await mostrar_borrados(Empresa, session)

# operaciones update

async def borrar_empresa(id: int, session: Session) -> Empresa | None:
    return await borrar_uno(Empresa, id, session)

async def restaurar_empresa(id: int, session: Session) -> Empresa | None:
    return await restaurar_registro(Empresa, id, session)