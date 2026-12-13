from sqlalchemy.exc import IntegrityError
from sqlmodel import Session
from backend.models.CodigoCiiu import CodigoCiiu, CodigoCiiuId
from backend.db.operaciones_genericas import crear_con_foreign, mostrar_todos, buscar_uno, borrar_uno, mostrar_borrados, restaurar_registro, mostrar_por_filtro_foraneo
from backend.models.Paises import PaisesId
from backend.models.Industria import IndustriaId
from backend.ErrorHander import DatosRepetidos

# Operaciones POST

async def crear_codigo(codigo: CodigoCiiu, session: Session) -> CodigoCiiuId:
    try:
        return await crear_con_foreign(CodigoCiiuId, {"id_pais":PaisesId, "id_industria":IndustriaId}, codigo, session)
    except IntegrityError:
        raise DatosRepetidos([codigo.codigo_ciiu, codigo.id_pais, codigo.id_industria])

# Operaciones GET

async def mostrar_codigos(session: Session) -> list[CodigoCiiuId]:
    return await mostrar_todos(CodigoCiiuId, session)

async def mostrar_un_codigo(id: int, session: Session) -> CodigoCiiuId:
    return await buscar_uno(CodigoCiiuId, id,  session)

async def mostrar_codigos_borrados(session: Session) -> list[CodigoCiiuId]:
    return await mostrar_borrados(CodigoCiiuId, session)

async def mostrar_codigos_pais(id_pais: int, session: Session) -> CodigoCiiuId:
    return await mostrar_por_filtro_foraneo(CodigoCiiuId, {id_pais:["id_pais", PaisesId]}, session)

async def mostrar_codigos_pais_industria(id_pais: int, id_industria: int, session: Session) -> CodigoCiiuId:
    return await mostrar_por_filtro_foraneo(CodigoCiiuId, {id_pais:["id_pais", PaisesId], id_industria:["id_industria", IndustriaId]}, session)

# Operaciones UPDATE

async def borrar_codigo(id: int, session: Session) -> CodigoCiiuId:
    return await borrar_uno(CodigoCiiuId, id, session)

async def restaurar_codigo(id: int, session: Session) -> CodigoCiiuId:
    return await restaurar_registro(CodigoCiiuId, id, session)
