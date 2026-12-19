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
from backend.models.PlanComercial import PlanComercial, PlanComercialBase
from backend.models.Persona import Persona

# operaciones POST
async def crear_plan_comercial(plan: PlanComercialBase, session: Session) -> PlanComercial:
    try:
        return await crear_con_foreign(PlanComercial, {"id_comercial":Persona, "id_analista_coorporativo":Persona}, plan, session)
    except IntegrityError:
        raise DatosRepetidos(valores=[plan.nombre_plan_comercial])

# operaciones GET
async def mostrar_planes_comerciales(session: Session) -> PlanComercial | None:
    return await mostrar_todos(PlanComercial, session)

async def mostrar_un_plan_comercial(id: int, session: Session) -> PlanComercial | None:
    return await buscar_uno(PlanComercial, id, session)

async def mostrar_planes_borrados(session: Session) -> PlanComercial | None:
    return await mostrar_borrados(PlanComercial, session)

async def mostrar_plan_persona(id_persona: int, session: Session) -> PlanComercial | None:
    return await mostrar_por_filtro_foraneo(PlanComercial, {id_persona:["id_persona", Persona]}, session)

# operaciones UPDATE

async def borrar_plan_comercial(id: int, session: Session) -> PlanComercial | None:
    return await borrar_uno(PlanComercial, id, session)

async def restautrar_plan_comercial(id: int, session: Session) -> PlanComercial | None:
    return await restaurar_registro(PlanComercial, id, session)