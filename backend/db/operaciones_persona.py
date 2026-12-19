from sqlalchemy.exc import IntegrityError, PendingRollbackError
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
from backend.models.Persona import Persona, PersonaBase


# operaciones POST
async def crear_persona(persona: PersonaBase, session: Session) -> Persona:
    try:
        return await crear(Persona, persona, session)
    except IntegrityError:
        raise DatosRepetidos([persona.correo])

# operaciones GET
async def mostrar_personas(session: Session) -> Persona | None:
    return await mostrar_todos(Persona, session)

async def mostrar_una_persona(id: int, session: Session) -> Persona | None:
    return await buscar_uno(Persona, id, session)

async def mostrar_personas_borradas(session: Session) -> Persona | None:
    return await mostrar_borrados(Persona, session)

# operaciones UPDATE

async def borrar_persona(id: int, session: Session) -> Persona | None:
    return await borrar_uno(Persona, id, session)

async def restautrar_persona(id: int, session: Session) -> Persona | None:
    return await restaurar_registro(Persona, id, session)