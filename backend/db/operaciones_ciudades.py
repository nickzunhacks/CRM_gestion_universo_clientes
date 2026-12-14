from sqlalchemy.exc import IntegrityError
from sqlmodel import Session, select

from backend.db.operaciones_genericas import (
    borrar_uno,
    buscar_uno,
    crear_con_foreign,
    mostrar_borrados,
    mostrar_por_filtro_foraneo,
    mostrar_todos,
    restaurar_registro,
)
from backend.ErrorHander import DatosRepetidos, NoExiste
from backend.models.CiudadesBase import Ciudades, CiudadesBase
from backend.models.PaisesBase import Paises
from backend.models.SubdivisionesBase import Subdivisiones

# operaciones POST

async def crear_ciudad(ciudad: CiudadesBase, session: Session) -> Ciudades:
    try:
        return await crear_con_foreign(Ciudades, {"id_subdivision":Subdivisiones}, ciudad, session)
    except IntegrityError:
        raise DatosRepetidos([ciudad.nombre_ciudad])

# operaciones GET

async def mostrar_ciudades(session: Session) -> list[Ciudades]:
    return await mostrar_todos(Ciudades, session)

async def mostrar_ciudad(id: int, session: Session) -> Ciudades:
    return await buscar_uno(Ciudades, id, session)

async def mostrar_ciudades_por_subdivision(id: int, session: Session) -> Ciudades:
    return await mostrar_por_filtro_foraneo(Ciudades, {id:["id_subdivision", Subdivisiones]}, session)

async def mostrar_ciudades_por_pais(id: int, session: Session) -> list[Ciudades]:
    if not await buscar_uno(Paises, id, session):
        raise NoExiste(id)
    consulta = (select(Ciudades)
                .join(Subdivisiones, Subdivisiones.id_subdivision == Ciudades.id_subdivision)
                .where(Subdivisiones.id_pais == id,
                       Ciudades.activo == True,
                       Subdivisiones.activo == True
                       )
                )
    return session.exec(consulta).all()

async def ciudades_borradas(session: Session) -> list[Ciudades]:
    return await mostrar_borrados(Ciudades, session)

# operaciones UPDATE

async def borrar_ciudad(id: int, session: Session) -> Ciudades:
    return await borrar_uno(Ciudades, id, session)

async def restaurar_ciudad(id: int, session: Session) -> Ciudades:
    return await restaurar_registro(Ciudades, id, session)