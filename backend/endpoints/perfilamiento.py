from fastapi import APIRouter

from backend.db.db_config import Conversation
from backend.db.operaciones_perfilamiento import (
    crear_perfilamiento,
    mostrar_perfilamientos,
    mostrar_un_perfilamiento,
    mostrar_perfilamientos_borrados,
    mostrar_perfilamiento_plan_comercial,
    mostrar_perfilamiento_empresas,
    borrar_perfilamiento,
    restautrar_perfilamiento
)
from backend.models.Perfilamiento import PerfilamientoBase

router = APIRouter()

#-------------------------------------------------------------| GET |-------------------------------------------------------------

@router.get("/perfilamientos")
async def get_perfilamientos(session: Conversation):
    return await mostrar_perfilamientos(session)

@router.get("/perfilamiento")
async def get_un_perfilamiento(id: int, session: Conversation):
    return await mostrar_un_perfilamiento(id, session)

@router.get("/perfilamiento_plan_comercial")
async def get_perfilamiento_plan_comercial(id: int, session: Conversation):
    return await mostrar_perfilamiento_plan_comercial(id, session)

@router.get("/perfilamiento_empresas")
async def get_perfilamiento_empresas(id: int, session: Conversation):
    return await mostrar_perfilamiento_empresas(id, session)

@router.get("/perfilamientos-borradas")
async def get_perfilamientos_borradas(session: Conversation):
    return await mostrar_perfilamientos_borrados(session)

#-------------------------------------------------------------| POST |-------------------------------------------------------------

@router.post("/perfilamiento")
async def post_perfilamiento(perfilamiento: PerfilamientoBase, session: Conversation):
    return await crear_perfilamiento(perfilamiento, session)

#-------------------------------------------------------------| UPDATE |-------------------------------------------------------------

@router.post("/perfilamiento-borrar")
async def perfilamiento_borrar(id: int, session: Conversation):
    return await borrar_perfilamiento(id, session)

@router.post("/perfilamiento-restaurar")
async def perfilamiento_restaurar(id: int, session: Conversation):
    return await restautrar_perfilamiento(id, session)