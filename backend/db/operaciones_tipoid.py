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
from backend.models.TipoIdentificacionBase import (
    TipoIdentificacion,
    TipoIdentificacionBase,
)


# operaciones POST
async def crear_tipo_identificacion(tipo: TipoIdentificacionBase, session: Session) -> TipoIdentificacion:
    try:
        return await crear(TipoIdentificacion, tipo, session)
    except IntegrityError:
        raise DatosRepetidos([tipo.nombre_tipo_identificacion])

# Operaciones GET
async def mostrar_tipos_id(session: Session) -> list[TipoIdentificacion]:
    return await mostrar_todos(TipoIdentificacion, session)

async def mostrar_tipo_id(id: int, session: Session) -> TipoIdentificacion | None:
    return await buscar_uno(TipoIdentificacion, id, session)

async def mostrar_tipos_id_borrads(session: Session) -> list[TipoIdentificacion]:
    return await mostrar_borrados(TipoIdentificacion, session)

# Operaciones UPTDATE
async def borrar_tipo_id(int: id, session: Session) -> TipoIdentificacion:
    return await borrar_uno(TipoIdentificacion, int, session)

async def restaurar_tipo_id(int: id, session: Session) -> TipoIdentificacion:
    return await restaurar_registro(TipoIdentificacion, int, session)