from sqlalchemy.exc import IntegrityError
from sqlmodel import Session
from backend.db.operaciones_genericas import (
    borrar_uno,
    buscar_uno,
    crear_con_foreign,
    mostrar_borrados,
    mostrar_todos,
    mostrar_por_filtro_foraneo,
    restaurar_registro,
)
from backend.ErrorHander import DatosRepetidos
from backend.models.Perfilamiento import Perfilamiento, PerfilamientoBase
from backend.models.Persona import Persona
from backend.models.EmpresaBase import Empresa
from backend.models.PlanComercial import PlanComercial

# operaciones POST
async def crear_perfilamiento(perfilamiento: PerfilamientoBase, session: Session) -> Perfilamiento:
    try:
        return await crear_con_foreign(Perfilamiento, {"id_empresa":Empresa, "id_plan_comercial":PlanComercial}, perfilamiento, session)
    except IntegrityError:
        raise DatosRepetidos(valores=[perfilamiento.id_plan_comercial, perfilamiento.id_empresa])

# operaciones GET
async def mostrar_perfilamientos(session: Session) -> Perfilamiento | None:
    return await mostrar_todos(Perfilamiento, session)

async def mostrar_un_perfilamiento(id: int, session: Session) -> Perfilamiento | None:
    return await buscar_uno(Perfilamiento, id, session)

async def mostrar_perfilamientos_borrados(session: Session) -> Perfilamiento | None:
    return await mostrar_borrados(Perfilamiento, session)

async def mostrar_perfilamiento_plan_comercial(id_plan: int, session: Session) -> Perfilamiento | None:
    return await mostrar_por_filtro_foraneo(Perfilamiento, {id_plan:["id_plan_comercial", PlanComercial]}, session)

async def mostrar_perfilamiento_empresas(id_empresa: int, session: Session) -> Perfilamiento | None:
    return await mostrar_por_filtro_foraneo(Perfilamiento, {id_empresa:["id_empresa", Empresa]}, session)

# operaciones UPDATE

async def borrar_perfilamiento(id: int, session: Session) -> Perfilamiento | None:
    return await borrar_uno(Perfilamiento, id, session)

async def restautrar_perfilamiento(id: int, session: Session) -> Perfilamiento | None:
    return await restaurar_registro(Perfilamiento, id, session)