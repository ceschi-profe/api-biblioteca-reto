"""Almacén en memoria de los libros de la biblioteca."""


class ErrorValidacion(Exception):
    """Los datos enviados no forman un libro válido."""


class LibroPrestado(Exception):
    """El libro ya está prestado."""


class AlmacenLibros:
    def __init__(self):
        self._libros = {}
        self._siguiente = 1

    def listar(self):
        return list(self._libros.values())

    def obtener(self, libro_id):
        return self._libros.get(libro_id)

    def crear(self, datos):
        if not isinstance(datos, dict):
            raise ErrorValidacion("Se esperaba un objeto JSON")
        titulo = str(datos.get("titulo", "")).strip()
        autor = str(datos.get("autor", "")).strip()
        if not titulo or not autor:
            raise ErrorValidacion("Faltan el titulo o el autor")
        libro = {"id": self._siguiente, "titulo": titulo, "autor": autor, "prestado": False}
        self._libros[libro["id"]] = libro
        self._siguiente += 1
        return libro

    def prestar(self, libro_id):
        libro = self._libros.get(libro_id)
        if libro is None:
            return None
        if libro["prestado"]:
            raise LibroPrestado("El libro ya esta prestado")
        libro["prestado"] = True
        return libro

    def devolver(self, libro_id):
        libro = self._libros.get(libro_id)
        if libro is None:
            return None
        libro["prestado"] = False
        return libro
