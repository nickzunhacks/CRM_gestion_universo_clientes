from fastapi import APIRouter

from backend.db.db_config import Conversation
from backend.db.operaciones_plan_comercial import (
    crear_plan_comercial,
    mostrar_planes_comerciales,
    mostrar_planes_borrados,
    mostrar_plan_persona,
    mostrar_borrados,
    borrar_plan_comercial,
    restautrar_plan_comercial
)
from backend.models.PlanComercial import PlanComercialBase
from backend.db.operaciones_plan_comercial import mostrar_un_plan_comercial

router = APIRouter()

#-------------------------------------------------------------| GET |-------------------------------------------------------------

@router.get("/planes-comercial")
async def get_planes_comerciales(session: Conversation):
    return await mostrar_planes_comerciales(session)

@router.get("/plan-comercial")
async def get_un_plan_comercial(id: int, session: Conversation):
    return await mostrar_un_plan_comercial(id, session)

@router.get("/planes-comerciales-borrados")
async def get_planes_borrados(session: Conversation):
    return await mostrar_planes_borrados(session)

@router.get("/planes-persona")
async def get_planes_persona(persona: int, session: Conversation):
    return await mostrar_plan_persona(persona, session)

#-------------------------------------------------------------| POST |-------------------------------------------------------------

@router.post("/plan-comercial")
async def post_plan_comercial(plan: PlanComercialBase, session: Conversation):
    return await crear_plan_comercial(plan, session)

#-------------------------------------------------------------| UPDATE |-------------------------------------------------------------

@router.post("/plan-borrar")
async def plan_borrar(id: int, session: Conversation):
    return await borrar_plan_comercial(id, session)

@router.post("/plan-restaurar")
async def plan_restaurar(id: int, session: Conversation):
    return await restautrar_plan_comercial(id, session)