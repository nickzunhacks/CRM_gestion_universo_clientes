from fastapi import APIRouter

from backend.db.db_config import Conversation
from backend.db.operaciones_ciudades import (
    borrar_ciudad,
    ciudades_borradas,
    crear_ciudad,
    mostrar_ciudad,
    mostrar_ciudades,
    mostrar_ciudades_por_pais,
    mostrar_ciudades_por_subdivision,
    restaurar_ciudad,
)
from backend.models.CiudadesBase import CiudadesBase

router = APIRouter()

#-------------------------------------------------------------| GET |-------------------------------------------------------------


@router.get("/ciudades")
async def get_ciudades(session: Conversation):
    return await mostrar_ciudades(session)

@router.get("/ciudad")
async def get_ciudad(id: int, session: Conversation):
    return await mostrar_ciudad(id, session)

@router.get("/ciudades-subdivision")
async def get_ciudades_subdivision(id: int, session: Conversation):
    return await mostrar_ciudades_por_subdivision(id, session)

@router.get("/ciudades-pais")
async def get_ciudades_pais(id: int, session: Conversation):
    return await mostrar_ciudades_por_pais(id, session)

@router.get("/ciudades-borradas")
async def get_ciudades_borradas(session: Conversation):
    return await ciudades_borradas(session)

#-------------------------------------------------------------| POST |-------------------------------------------------------------

@router.post("/ciudades")
async def post_ciudades(ciudad: CiudadesBase, session: Conversation):
    return await crear_ciudad(ciudad, session)

#-------------------------------------------------------------| UPDATE |-------------------------------------------------------------

@router.post("/ciudades-borrar")
async def ciudad_borrar(id: int, session: Conversation):
    return await borrar_ciudad(id, session)

@router.post("/ciudad-restaurar")
async def ciudad_restaurar(id: int, session: Conversation):
    return await restaurar_ciudad(id, session)