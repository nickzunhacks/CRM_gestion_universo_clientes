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
from backend.models.EmpresaBase import EmpresaBase, Empresa

# operaciones post

async def crear_empresa(empresa: EmpresaBase, session: Session) -> Empresa | None:
    try:
        return await crear(Empresa, empresa, session)
    except IntegrityError:
        raise DatosRepetidos([empresa.pais_empresa, empresa.tipo_identificacion_empresa, empresa.numero_identificacion_empresa])

# operaciones get

async def mostrar_una_empresa(id: int, session: Session) -> Empresa | None:
    return await buscar_uno(Empresa, id, session)

async def mostrar_empresas(session: Session) -> Empresa | None:
    return await mostrar_todos(Empresa, session)

async def mostrar_empresas_borradas(session: Session) -> Empresa | None:
    return await mostrar_borrados(Empresa, session)

# operaciones update

async def borrar_empresa(id: int, session: Session) -> Empresa | None:
    return await borrar_uno(Empresa, id, session)

async def restaurar_empresa(id: int, session: Session) -> Empresa | None:
    return await restaurar_registro(Empresa, id, session)