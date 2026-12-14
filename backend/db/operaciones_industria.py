from sqlalchemy.exc import IntegrityError
from sqlmodel import Session

from backend.db.operaciones_genericas import (
    borrar_uno,
    buscar_uno,
    crear,
    mostrar_borrados,
    mostrar_todos,
    restaurar_registro,
)
from backend.ErrorHander import DatosRepetidos
from backend.models.IndustriaBase import Industria, IndustriaBase


# operaciones POST
async def crear_industria(industria: IndustriaBase, session: Session) -> Industria:
    try:
        return await crear(Industria, industria, session)
    except IntegrityError:
        raise DatosRepetidos([industria.nombre_industria])

# operaciones GET
async def mostrar_industrias(session: Session) -> Industria | None:
    return await mostrar_todos(Industria, session)

async def mostrar_una_industria(id: int, session: Session) -> Industria | None:
    return await buscar_uno(Industria, id, session)

async def mostrar_industrias_borradas(session: Session) -> Industria | None:
    return await mostrar_borrados(Industria, session)

# operaciones UPDATE

async def borrar_industria(id: int, session: Session) -> Industria | None:
    return await borrar_uno(Industria, id, session)

async def restautrar_industria(id: int, session: Session) -> Industria | None:
    return await restaurar_registro(Industria, id, session)