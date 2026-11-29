# API de biblioteca · Reto final del Tema 8

Este paquete contiene una API (interfaz de programación de aplicaciones) de biblioteca escrita en Python con Flask. Incluye el código en `app/`, las pruebas en `tests/`, las dependencias con versiones fijas, el `Dockerfile` y el smoke test (`scripts/smoke.sh`). El trabajo en GitHub se describe en «Guía del reto final - Tema 8» (Moodle: Guía del reto final Clase 8: Proyecto aplicado y defensa técnica).

## Verificar las pruebas en local

Abrir una terminal en la carpeta descomprimida `api-biblioteca`. Ejecutar las líneas de su terminal para crear y activar el entorno virtual, instalar las dependencias de desarrollo y correr las pruebas y el lint.

<table>
<tr><th>Git Bash</th><th>WSL (Ubuntu)</th><th>PowerShell</th></tr>
<tr><td valign="top">

**Lenguaje: Bash**

```bash
python -m venv .venv
source .venv/Scripts/activate
python -m pip install -r requirements-dev.txt
python -m pytest -q
ruff check .
```

</td><td valign="top">

**Lenguaje: Bash**

```bash
python3 -m venv .venv
source .venv/bin/activate
python -m pip install -r requirements-dev.txt
python -m pytest -q
ruff check .
```

</td><td valign="top">

**Lenguaje: PowerShell**

```powershell
python -m venv .venv
Set-ExecutionPolicy -Scope Process -ExecutionPolicy Bypass -Force
.\.venv\Scripts\Activate.ps1
python -m pip install -r requirements-dev.txt
python -m pytest -q
ruff check .
```

</td></tr>
</table>

En WSL, trabajar en la carpeta personal de Ubuntu. En PowerShell, la política de ejecución de ese bloque solo se aplica a la ventana actual.

**Resultado esperado en las tres terminales:** pytest informa `14 passed` y ruff informa `All checks passed!`.
