from fastapi import APIRouter

from backend.db.db_config import Conversation
from backend.db.operaciones_codigo_ciiu import (
    borrar_codigo,
    crear_codigo,
    mostrar_codigos,
    mostrar_codigos_borrados,
    mostrar_codigos_pais,
    mostrar_codigos_pais_industria,
    mostrar_un_codigo,
    restaurar_codigo,
)
from backend.models.CodigoCiiuBase import CodigoCiiuBase

router = APIRouter()

#-------------------------------------------------------------| GET |-------------------------------------------------------------

@router.get("/codigos-ciiu")
async def get_codigos(session: Conversation):
    return await mostrar_codigos(session)

@router.get("/codigo-ciiu")
async def get_un_codigo(id: int, session: Conversation):
    return await mostrar_un_codigo(id, session)

@router.get("/codigos-ciiu-borrados")
async def get_codigos_borrados(session: Conversation):
    return await mostrar_codigos_borrados(session)

@router.get("/codigos-ciiu-pais")
async def get_codigos_pais(pais: int, session: Conversation):
    return await mostrar_codigos_pais(pais, session)

@router.get("/codigos-ciiu-pais-industria")
async def get_codigos_pais_industria(pais: int, industria: int, session: Conversation):
    return await mostrar_codigos_pais_industria(pais, industria, session)

#-------------------------------------------------------------| POST |-------------------------------------------------------------

@router.post("/codigo-ciiu")
async def post_codigo(codigo: CodigoCiiuBase, session: Conversation):
    return await crear_codigo(codigo, session)

#-------------------------------------------------------------| UPDATE |-------------------------------------------------------------

@router.post("/codigo-ciiu-borrar")
async def codigo_borrar(id: int, session: Conversation):
    return await borrar_codigo(id, session)

@router.post("/codigo-ciiu-restaurar")
async def codigo_restaurar(id: int, session: Conversation):
    return await restaurar_codigo(id, session)