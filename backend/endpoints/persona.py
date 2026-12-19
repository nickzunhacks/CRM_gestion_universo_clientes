from fastapi import APIRouter

from backend.db.db_config import Conversation
from backend.db.operaciones_persona import (
    crear_persona,
    mostrar_personas,
    mostrar_una_persona,
    mostrar_personas_borradas,
    borrar_persona,
    restautrar_persona
)
from backend.models.Persona import PersonaBase

router = APIRouter()

#-------------------------------------------------------------| GET |-------------------------------------------------------------

@router.get("/personas")
async def get_personas(session: Conversation):
    return await mostrar_personas(session)

@router.get("/persona")
async def get_una_persona(id: int, session: Conversation):
    return await mostrar_una_persona(id, session)

@router.get("/personas-borradas")
async def get_personas_borradas(session: Conversation):
    return await mostrar_personas_borradas(session)

#-------------------------------------------------------------| POST |-------------------------------------------------------------

@router.post("/persona")
async def post_personas(industria: PersonaBase, session: Conversation):
    return await crear_persona(industria, session)

#-------------------------------------------------------------| UPDATE |-------------------------------------------------------------

@router.post("/persona-borrar")
async def persona_borrar(id: int, session: Conversation):
    return await borrar_persona(id, session)

@router.post("/persona-restaurar")
async def persona_restaurar(id: int, session: Conversation):
    return await restautrar_persona(id, session)