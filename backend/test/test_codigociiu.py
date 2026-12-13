from backend.models.CodigoCiiu import CodigoCiiuId
from backend.models.Paises import PaisesId
from backend.models.Industria import IndustriaId

"""
pruebas
1. que se cree con los datos correctos
2. que al crear un codigo por un pais que no existe, se lance una excepcion
3. que al crear un codigo por una industria que no existe, se lance una excepcion
4. que al intentar crear un codigo con pais borrado, salga un exepcion
5. que al intentar crear un codigo con industria borrada, salga un exepcion
6. que se muestre la excepcion si se encuentra borrado y se quiere borrar
7. que se muestre la excepcion si se busca un registro borrado 
8. que muestre vacio si no existe en la db 
9. que muestre las borrados 
10. que lance lista vacia si no hay borrados 
11. crear registros y que mostrar_todos si los muestre 
12. que al restaurar un registro su estado "activo" sea true 
13. que al intentar meter un registro con el mismo codigo ciiu, no se pueda y salga una excepción 
14. que al buscar codigos por pais si salgan por pais
15. que si se busca codigo por pais que no existe, retorne excepcion
16. que si se busca codigo por un pais borrado, retorne exception
17. que al buscar codigos por industria si salgan por industria
18. que si se busca codigo por industria que no existe, retorne excepcion
19. que si se busca codigo por una industria borrada, retorne exception
20. que al intentar restaurar un registro que esta activo, salga exepcion
"""


class TestCodigosCiiu:

    def cargar_db(self, session):
        colombia = PaisesId(nombre_pais="Colombia", nombre_subdivisiones="Departamentos")
        ecuador = PaisesId(nombre_pais="Ecuador", nombre_subdivisiones="Provincias")
        agricola = IndustriaId(nombre_industria="Sector Agricola")
        comercio = IndustriaId(nombre_industria="comercio al por mayor")
        carne = IndustriaId(nombre_industria="Industrias manufactureras (Elaboración de productos alimenticios)")
        session.add_all([colombia, ecuador, agricola, comercio, carne])
        session.commit()
        cultivo_cereales = CodigoCiiuId(id_pais=1, codigo_ciiu="0111", descripcion="Cultivo de cereales (excepto arroz), legumbres y semillas oleaginosas", id_industria=1)
        cultivo_arroz = CodigoCiiuId(id_pais=1, codigo_ciiu="0112", descripcion="Cultivo de arroz", id_industria=1)
        cultivo_raices = CodigoCiiuId(id_pais=1, codigo_ciiu="0113", descripcion="Cultivo de hortalizas, raíces y tubérculos", id_industria=1)
        venta_quimicos = CodigoCiiuId(id_pais=2, codigo_ciiu="G4669.12", descripcion="Venta al por mayor de abonos y productos químicos de uso agrícola", id_industria=2)
        session.add_all([cultivo_cereales, cultivo_arroz, cultivo_raices, venta_quimicos])
        session.commit()

    def cargar_json(self):
        cultivo_cereales = {
            "id_pais":1,
            "codigo_ciiu":"0111",
            "descripcion":"Cultivo de cereales (excepto arroz), legumbres y semillas oleaginosas",
            "id_industria": 1
        }
        cultivo_arroz = {
            "id_pais": 1,
            "codigo_ciiu": "0112",
            "descripcion": "Cultivo de arroz",
            "id_industria": 1
        }
        cultivo_raices = {
            "id_pais": 1,
            "codigo_ciiu": "0113",
            "descripcion": "Cultivo de hortalizas, raíces y tubérculos",
            "id_industria": 1
        }
        cultivo_quimicos = {
            "id_pais": 2,
            "codigo_ciiu": "G4669.12",
            "descripcion": "Venta al por mayor de abonos y productos químicos de uso agrícola",
            "id_industria": 2
        }
        cultivo_maiz = {
            "id_pais": 2,
            "codigo_ciiu": "A0111.12",
            "descripcion": "Cultivo de maíz (incluye variedades para grano y otros usos agrícolas).",
            "id_industria": 1
        }

        carne = {
            "id_pais": 2,
            "codigo_ciiu": "C1010.11",
            "descripcion": "Explotación de mataderos que realizan actividades de sacrificio, faenamiento, preparación y empacado de carne",
            "id_industria": 3
        }

        return [cultivo_cereales, cultivo_arroz, cultivo_raices, cultivo_quimicos, cultivo_maiz, carne]

    # 1. que se cree con los datos correctos
    def test_crear_codigo(self, session, client):
        self.cargar_db(session)
        ciiu_carne = self.cargar_json()[-1]
        r = client.post("/codigo-ciiu", json=ciiu_carne)
        res = r.json()
        assert r.status_code == 200
        assert res["codigo_ciiu"] == "C1010.11"
        assert res["descripcion"] == "Explotación de mataderos que realizan actividades de sacrificio, faenamiento, preparación y empacado de carne"
        assert res["id_industria"] == 3
        assert res["id_pais"] == 2

    # 2. que al crear un codigo por un pais que no existe, se lance una excepcion
    def test_codigo_pais_no_existente(self, client):
        codigo = self.cargar_json()[0]
        r = client.post("/codigo-ciiu", json=codigo)

        # el manejo de error debe arrojar un codigo 422 de Unprocessable Entity ya que la clave foranea no existe
        assert r.status_code == 422
        assert r.json()["detail"] == f"la clave foranea id_pais no tiene registro con el valor 1"

    # 3. que al crear un codigo por una industria que no existe, se lance una excepcion
    def test_codigo_industria_no_existente(self, session, client):
        self.cargar_db(session)
        codigo = self.cargar_json()[0]
        codigo["id_industria"] = 9
        r = client.post("/codigo-ciiu", json=codigo)

        # el manejo de error debe arrojar un codigo 422 de Unprocessable Entity ya que la clave foranea no existe
        assert r.status_code == 422
        assert r.json()["detail"] == f"la clave foranea id_industria no tiene registro con el valor 9"

    # 4. que al intentar crear un codigo con pais borrado, salga un exepcion
    def test_codigo_pais_borrado(self, client, session):
        pais = PaisesId(nombre_pais="Colombia", nombre_subdivisiones="Departamento", activo=False)
        session.add(pais)
        session.commit()
        codigo = self.cargar_json()[0]
        r = client.post("/codigo-ciiu", json=codigo)
        res = r.json()
        assert r.status_code == 410
        assert res["detail"] == "El registro 1 se encuentra borrado"

    # 5. que al intentar crear un codigo con industria borrada, salga un exepcion
    def test_codigo_industria_borrado(self, client, session):
        pais = PaisesId(nombre_pais="Colombia", nombre_subdivisiones="Departamento")
        industria = IndustriaId(nombre_industria="Industria", activo=False)
        session.add_all([pais, industria])
        session.commit()
        codigo = self.cargar_json()[0]
        r = client.post("/codigo-ciiu", json=codigo)
        res = r.json()
        assert r.status_code == 410
        assert res["detail"] == "El registro 1 se encuentra borrado"

    # 6. que se muestre la excepcion si se encuentra borrado y se quiere borrar
    def test_borrar_codigo_borrado(self, client, session):
        self.cargar_db(session)
        codigo = session.get(CodigoCiiuId, 1)
        codigo.activo = False
        session.commit()
        r = client.post("/codigo-ciiu-borrar", params={"id":1})
        res = r.json()
        assert r.status_code == 410
        assert res["detail"] == "El registro 1 se encuentra borrado"

    # 7. que se muestre la excepcion si se busca un registro borrado
    def test_buscar_codigo_borrado(self, client, session):
        self.cargar_db(session)
        codigo = session.get(CodigoCiiuId, 1)
        codigo.activo = False
        session.commit()

        r = client.get("/codigo-ciiu", params={"id":1})
        res = r.json()

        assert r.status_code == 410
        assert res["detail"] == "El registro 1 se encuentra borrado"

    # 8. que muestre vacio si no existe en la db
    def test_buscar_codigo_inexistente(self, client, session):
        r = client.get("/codigo-ciiu", params={"id":1})
        res = r.json()
        assert r.status_code == 200
        assert not res

    # 9. que muestre las borrados
    def test_codigos_borradas(self, client, session):
        self.cargar_db(session)
        codigo = session.get(CodigoCiiuId, 1)
        codigo2 = session.get(CodigoCiiuId, 2)
        codigo.activo = False
        codigo2.activo = False
        session.commit()
        r = client.get("/codigos-ciiu-borrados")
        res = r.json()
        assert r.status_code == 200
        assert res[0]["codigo_ciiu"] == "0111"
        assert res[1]["codigo_ciiu"] == "0112"

    # 10. que lance lista vacia si no hay borrados
    def test_codigos_borradas_vacio(self, client, session):
        self.cargar_db(session)
        r = client.get("/codigos-ciiu-borrados")
        res = r.json()
        assert r.status_code == 200
        assert res == []

    # 11. crear registros y que mostrar_todos si los muestre
    def test_codigos_mostrar(self, client, session):
        self.cargar_db(session)
        r = client.get("/codigos-ciiu")
        res = r.json()
        assert r.status_code == 200
        assert len(res) == 4

    # 12. que al restaurar un registro su estado "activo" sea true
    def test_codigos_restaurar(self, client, session):
        self.cargar_db(session)
        codigo = session.get(CodigoCiiuId, 1)
        codigo.activo = False
        session.commit()
        r = client.post("/codigo-ciiu-restaurar", params={"id":1})
        res = r.json()
        assert r.status_code == 200
        assert res["codigo_ciiu"] == "0111"
        assert res["activo"] == True

    # 13. que al intentar meter un registro con el mismo codigo ciiu, no se pueda y salga una excepción
    def test_codigo_repetido(self, client, session):
        self.cargar_db(session)
        repetido = self.cargar_json()[0]
        en_db = session.get(CodigoCiiuId, 1)
        print(en_db)
        print(repetido)
        r = client.post("/codigo-ciiu", json=repetido)
        res = r.json()
        assert r.status_code == 409
        assert res["detail"] == "los valores ['0111', 1, 1] ya se encuentran registrados"

    # 14. que al buscar codigos por pais si salgan por pais
    def test_codigo_pais(self, session, client):
        self.cargar_db(session)
        r = client.get("/codigos-ciiu-pais", params={"pais":1})
        res = r.json()
        assert r.status_code == 200
        assert len(res) == 3
        assert res[0]["codigo_ciiu"] == "0111"
        assert res[1]["codigo_ciiu"] == "0112"
        assert res[2]["codigo_ciiu"] == "0113"
        r = client.get("/codigos-ciiu-pais", params={"pais": 2})
        res = r.json()
        assert r.status_code == 200
        assert len(res) == 1
        assert res[0]["codigo_ciiu"] == "G4669.12"

    # 15. que si se busca codigo por pais que no existe, retorne excepcion
    def test_codigo_pais_inexistente(self, session, client):
        self.cargar_db(session)
        r = client.get("/codigos-ciiu-pais", params={"pais":4})
        res = r.json()
        assert r.status_code == 404
        assert res["detail"] == "4 no existe"
