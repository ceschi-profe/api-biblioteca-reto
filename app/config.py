"""Configuración de la API, leída de variables de entorno."""

import os
from dataclasses import dataclass


@dataclass(frozen=True)
class Config:
    ambiente: str = "desarrollo"
    version: str = "dev"

    @classmethod
    def desde_entorno(cls):
        return cls(
            ambiente=os.environ.get("APP_ENV", "desarrollo"),
            version=os.environ.get("APP_VERSION", "dev"),
        )
