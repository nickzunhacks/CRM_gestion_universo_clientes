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
from backend.models.PaisesBase import Paises
from backend.models.SubdivisionesBase import Subdivisiones, SubdivisionesBase

# operaciones post

async def crear_subdivision(subdivision: SubdivisionesBase, session: Session) -> Subdivisiones:
    try:
        return await crear_con_foreign(Subdivisiones, {"id_pais":Paises}, subdivision, session)
    except IntegrityError:
        raise DatosRepetidos(valores=[subdivision.nombre_subdivision, subdivision.id_pais])

# operaciones get

async def mostrar_subdivisiones(session: Session) -> Subdivisiones:
    return await mostrar_todos(Subdivisiones, session)

async def mostrar_una_subdivision(id: int, session: Session) -> Subdivisiones:
    return await buscar_uno(Subdivisiones, id, session)

async def mostrar_subdivisiones_borradas(session: Session) -> Subdivisiones:
    return await mostrar_borrados(Subdivisiones, session)

async def mostrar_subdivisiones_pais(id_pais: int, session: Session) -> Subdivisiones:
    return await mostrar_por_filtro_foraneo(Subdivisiones, {id_pais:["id_pais", Paises]}, session)

# operaciones update

async def borrar_subdivision(id: int, session: Session) -> Subdivisiones:
    return await borrar_uno(Subdivisiones, id, session)

async def restaurar_subdivision(id: int, session: Session) -> Subdivisiones:
    return await restaurar_registro(Subdivisiones, id, session)