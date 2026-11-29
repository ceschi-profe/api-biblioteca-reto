import pytest

from app import create_app
from app.config import Config


@pytest.fixture
def cliente():
    return create_app(Config()).test_client()


def crear(cliente, titulo="Rayuela", autor="Julio Cortázar"):
    return cliente.post("/libros", json={"titulo": titulo, "autor": autor})


def test_health_responde_ok(cliente):
    respuesta = cliente.get("/health")
    assert respuesta.status_code == 200
    assert respuesta.get_json() == {"estado": "ok"}


def test_version_por_defecto(cliente):
    assert cliente.get("/version").get_json() == {"version": "dev", "ambiente": "desarrollo"}


def test_version_refleja_la_configuracion():
    cliente = create_app(Config(ambiente="staging", version="abc123")).test_client()
    assert cliente.get("/version").get_json() == {"version": "abc123", "ambiente": "staging"}


def test_lista_vacia_al_iniciar(cliente):
    assert cliente.get("/libros").get_json() == []


def test_crear_libro(cliente):
    respuesta = crear(cliente)
    assert respuesta.status_code == 201
    assert respuesta.get_json() == {
        "id": 1,
        "titulo": "Rayuela",
        "autor": "Julio Cortázar",
        "prestado": False,
    }


def test_crear_libro_sin_autor_falla(cliente):
    respuesta = cliente.post("/libros", json={"titulo": "Rayuela"})
    assert respuesta.status_code == 400


def test_crear_libro_sin_json_falla(cliente):
    assert cliente.post("/libros", data="texto").status_code == 400


def test_obtener_libro(cliente):
    crear(cliente)
    assert cliente.get("/libros/1").get_json()["titulo"] == "Rayuela"


def test_obtener_libro_inexistente(cliente):
    assert cliente.get("/libros/99").status_code == 404


def test_prestar_libro(cliente):
    crear(cliente)
    respuesta = cliente.post("/libros/1/prestamo")
    assert respuesta.status_code == 200
    assert respuesta.get_json()["prestado"] is True


def test_prestar_libro_ya_prestado(cliente):
    crear(cliente)
    cliente.post("/libros/1/prestamo")
    assert cliente.post("/libros/1/prestamo").status_code == 409


def test_prestar_libro_inexistente(cliente):
    assert cliente.post("/libros/99/prestamo").status_code == 404


def test_devolver_libro(cliente):
    crear(cliente)
    cliente.post("/libros/1/prestamo")
    respuesta = cliente.delete("/libros/1/prestamo")
    assert respuesta.status_code == 200
    assert respuesta.get_json()["prestado"] is False


def test_devolver_libro_inexistente(cliente):
    assert cliente.delete("/libros/99/prestamo").status_code == 404
