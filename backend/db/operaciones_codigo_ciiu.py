from sqlalchemy.exc import IntegrityError
from sqlmodel import Session

from backend.db.operaciones_genericas import (
    borrar_uno,
    buscar_uno,
    crear_con_foreign,
    mostrar_borrados,
    mostrar_por_filtro_foraneo,
    mostrar_todos,
    restaurar_registro,
)
from backend.ErrorHander import DatosRepetidos
from backend.models.CodigoCiiuBase import CodigoCiiu, CodigoCiiuBase
from backend.models.IndustriaBase import Industria
from backend.models.PaisesBase import Paises

# Operaciones POST

async def crear_codigo(codigo: CodigoCiiuBase, session: Session) -> CodigoCiiu:
    try:
        return await crear_con_foreign(CodigoCiiu, {"id_pais":Paises, "id_industria":Industria}, codigo, session)
    except IntegrityError:
        raise DatosRepetidos([codigo.codigo_ciiu, codigo.id_pais, codigo.id_industria])

# Operaciones GET

async def mostrar_codigos(session: Session) -> list[CodigoCiiu]:
    return await mostrar_todos(CodigoCiiu, session)

async def mostrar_un_codigo(id: int, session: Session) -> CodigoCiiu:
    return await buscar_uno(CodigoCiiu, id, session)

async def mostrar_codigos_borrados(session: Session) -> list[CodigoCiiu]:
    return await mostrar_borrados(CodigoCiiu, session)

async def mostrar_codigos_pais(id_pais: int, session: Session) -> CodigoCiiu:
    return await mostrar_por_filtro_foraneo(CodigoCiiu, {id_pais:["id_pais", Paises]}, session)

async def mostrar_codigos_pais_industria(id_pais: int, id_industria: int, session: Session) -> CodigoCiiu:
    return await mostrar_por_filtro_foraneo(CodigoCiiu, {id_pais:["id_pais", Paises], id_industria:["id_industria", Industria]}, session)

# Operaciones UPDATE

async def borrar_codigo(id: int, session: Session) -> CodigoCiiu:
    return await borrar_uno(CodigoCiiu, id, session)

async def restaurar_codigo(id: int, session: Session) -> CodigoCiiu:
    return await restaurar_registro(CodigoCiiu, id, session)
