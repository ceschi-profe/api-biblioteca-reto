"""API de biblioteca: la aplicación del reto final del curso."""

import logging

from flask import Flask, jsonify, request

from .config import Config
from .libros import AlmacenLibros, ErrorValidacion, LibroPrestado

log = logging.getLogger("api_biblioteca")


def create_app(config=None):
    cfg = config or Config.desde_entorno()
    app = Flask(__name__)
    almacen = AlmacenLibros()

    logging.basicConfig(level=logging.INFO, format="%(asctime)s %(levelname)s %(name)s %(message)s")
    log.info("Iniciando API de biblioteca version=%s ambiente=%s", cfg.version, cfg.ambiente)

    @app.get("/health")
    def health():
        return jsonify(estado="ok")

    @app.get("/version")
    def version():
        return jsonify(version=cfg.version, ambiente=cfg.ambiente)

    @app.get("/libros")
    def listar_libros():
        return jsonify(almacen.listar())

    @app.get("/libros/<int:libro_id>")
    def obtener_libro(libro_id):
        libro = almacen.obtener(libro_id)
        if libro is None:
            return jsonify(error="Libro no encontrado"), 404
        return jsonify(libro)

    @app.post("/libros")
    def crear_libro():
        try:
            libro = almacen.crear(request.get_json(silent=True))
        except ErrorValidacion as error:
            return jsonify(error=str(error)), 400
        return jsonify(libro), 201

    @app.post("/libros/<int:libro_id>/prestamo")
    def prestar_libro(libro_id):
        try:
            libro = almacen.prestar(libro_id)
        except LibroPrestado as error:
            return jsonify(error=str(error)), 409
        if libro is None:
            return jsonify(error="Libro no encontrado"), 404
        return jsonify(libro)

    @app.delete("/libros/<int:libro_id>/prestamo")
    def devolver_libro(libro_id):
        libro = almacen.devolver(libro_id)
        if libro is None:
            return jsonify(error="Libro no encontrado"), 404
        return jsonify(libro)

    return app
