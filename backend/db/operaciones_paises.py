from sqlmodel import Session

from backend.db.operaciones_genericas import (
    borrar_uno,
    buscar_uno,
    crear,
    mostrar_borrados,
    mostrar_todos,
    restaurar_registro,
)
from backend.models.PaisesBase import Paises, PaisesBase

# operaciones post

async def crear_pais(pais: PaisesBase, session: Session) -> Paises | None:
    return await crear(Paises, pais, session)

# operaciones get

async def mostrar_un_pais(id: int, session: Session) -> Paises | None:
    return await buscar_uno(Paises, id, session)

async def mostrar_paises(session: Session) -> Paises | None:
    return await mostrar_todos(Paises, session)

async def mostrar_paises_borrados(session: Session) -> Paises | None:
    return await mostrar_borrados(Paises, session)

# operaciones update

async def borrar_pais(id: int, session: Session) -> Paises | None:
    return await borrar_uno(Paises, id, session)

async def restaurar_pais(id: int, session: Session) -> Paises | None:
    return await restaurar_registro(Paises, id, session)