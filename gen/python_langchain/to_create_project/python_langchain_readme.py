import os
from helpers.helper_file import HelperFile


class PythonLangchainReadme:

    def invoke(self, full_path, project_name):
        """
        Genera el archivo.
        """

        folder_path = os.path.join(full_path)

        content = r'''# __PROJECT_NAME__

## Ejecutar proyecto

```sh
python -m cli
```

# Mostrar tree

```sh
tree -a -I '.git|.venv|venv|node_modules|__pycache__|dist|build|.DS_Store'
```

## Crear entorno virtual

### Conda (opcional)

```sh
conda create -n project python=3.13
conda activate project
conda deactivate
conda env list
conda env remove -n project                     # Eliminar el entorno (desactivarlo antes)
```

### Venv — macOS / Linux

```sh
python3 -m venv .venv                           # Crea el entorno
source .venv/bin/activate                       # Activar entorno
deactivate                                      # Desactivar entorno
```

### Venv — Windows (PowerShell)

```powershell
py -m venv .venv
.\.venv\Scripts\Activate.ps1                    # Activar entorno
deactivate                                      # Desactivar entorno
.venv\Scripts\activate.bat                      # Venv — Windows (CMD)
```

## Actualizar pip

```sh
python -m pip install --upgrade pip
```

## Dependencias — requirements.txt

```sh
python -m pip list                              # Ver paquetes instalados
python -m pip freeze                            # Ver paquetes con versiones
python -m pip freeze > requirements.txt         # Exportar entorno actual
python -m pip install -r requirements.txt       # Restaurar dependencias
python -m pip check                             # Detectar conflictos
```

### Si no tienes requirements.txt

```sh
python -m pip install pipreqs
pipreqs . --force                               # Generar desde imports; revisar resultado
```

## Instalar paquetes

```sh
python -m pip install requests                  # Conexiones HTTP / API
python -m pip install schedule                  # Tareas programadas
python -m pip show requests                     # Detalles de un paquete
python -m pip uninstall requests                # Desinstalar paquete
```

## Ejecutar archivos Python

```sh
python -m cli                                   # Ejecutar como módulo
python cli.py                                   # Ejecutar archivo Python
python3 cli.py                                  # Ejecutar con Python 3 (macOS/Linux)
```

## VS Code — Seleccionar intérprete

`Cmd + Shift + P` (macOS) o `Ctrl + Shift + P` (Windows) → **Python: Select Interpreter**.

- macOS / Linux: `.venv/bin/python`
- Windows: `.venv\Scripts\python.exe`

## LangChain / Ollama

```sh
# ============================================
# LANGCHAIN + OLLAMA + INTERNET
# ============================================
python -m pip install -U langchain                     # Framework para agentes y herramientas de IA
python -m pip install -U langchain-ollama              # Integración de LangChain con Ollama
python -m pip install -U ddgs                          # Búsquedas en Internet sin API Key

# ============================================
# UTILIDADES
# ============================================
python -m pip install rich                             # Colores, tablas y paneles en terminal
python -m pip install prompt-toolkit                   # Ejecucion multilineas en el terminal
python -m pip install python-dotenv                    # Gestionar variables de entorno (.env)

```


## Cron

```sh

# ============================================
# AUTOMATIZACIÓN - CRON
# ============================================
python -m pip install schedule                         # Programar tareas automáticas

```


## Base datos

```sh
# ============================================
# BASE DE DATOS
# ============================================
python -m pip install sqlalchemy "psycopg[binary]"     # ORM SQLAlchemy + PostgreSQL
pip install "APScheduler>=3.10,<4"

```


## MCP

```sh
# ============================================
# MCP
# ============================================
python -m pip install "mcp>=1.0,<2.0" langchain-mcp-adapters

```


## PDF

```sh
# ============================================
# By PDF
# ============================================
python -m pip install pymupdf pillow

```


# Minecraft RCON

```sh

python -m pip install mcrcon

```

'''

        content = content.replace("__PROJECT_NAME__", project_name)

        # Crear el archivo
        HelperFile.write(
            folder_path=folder_path,
            file_name="readme.md",
            content=content
        )