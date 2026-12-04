## Project

## MCP

Este repositorio ya incluye un servidor MCP por `stdio` en [`mcp_server.py`](/Users/dorian/PythonProjects/splytin_mcp/mcp_server.py).

### Ejecutar

```sh
source .venv/bin/activate             # Activar el entorno virtual venv
python -m cli                         # Ejecutar el modulo en el terminal
```

### Tools disponibles

- `create_python_django_project`
- `create_python_django_crud`
- `create_react_project`
- `create_php_project`

### Ejemplo de configuración MCP

```json
{
  "mcpServers": {
    "project-generator": {
      "command": "python3",
      "args": ["/Users/dorian/PythonProjects/splytin_mcp/mcp_server.py"]
    }
  }
}

{
  "mcpServers": {
    "project-generator": {
      "command": "/Users/dorian/PythonProjects/splytin_mcp/.venv/bin/python",
      "args": [
        "/Users/dorian/PythonProjects/splytin_mcp/mcp_server.py"
      ]
    }
  }
}
```

```json
{
  "mcpServers": {
    "project-generator": {
      "command": "python3",
      "args": ["/Users/milena/workspaces/WorkSpacePython/PROJECTS/splytin_mcp"]
    }
  }
}
```

### Smoke test local

```sh
python3 tests/test_mcp.py
```

### Notas

- El CLI interactivo actual sigue funcionando.
- El MCP usa la misma lógica de generación, pero sin menús ni `input()`.
- Si vas a ejecutar generadores reales, necesitarás tener instaladas las dependencias del proyecto y las herramientas externas que cada stack use, por ejemplo `python3`, `npm` o `composer`.



## Project

## Crear entorno virtual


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


## Ejecutar archivos Python
```sh
python -m cli                                   # Ejecutar como módulo
python cli.py                                   # Ejecutar archivo Python
python3 cli.py                                  # Ejecutar con Python 3 (macOS/Linux)
```


# Mostrar tree

```sh
tree -a -I '.git|.venv|venv|node_modules|__pycache__|dist|build|.DS_Store'
```


## Libraries gen

```sh

# Console / Terminal
python -m pip install rich               # Colores, tablas y paneles
python -m pip install prompt-toolkit     # Consola interactiva e historial
python -m pip install questionary        # Menús interactivos
python -m pip install colorama           # Compatibilidad de colores ANSI

# HTTP / API
python -m pip install requests           # Peticiones HTTP y APIs

# Scheduling / Cronjobs
python -m pip install schedule           # Tareas programadas

# Utilities
python -m pip install inflect            # Singularización y pluralización
python -m pip install python-dotenv      # Variables de entorno (.env)
python -m pip install json5              # Lectura de JSON y JSON5

# Database / ORM
python -m pip install sqlalchemy         # ORM para bases de datos
python -m pip install alembic            # Migraciones de bases de datos
python -m pip install psycopg2-binary    # PostgreSQL
python -m pip install pymysql            # MySQL / MariaDB

# Development Tools
python -m pip install pipreqs            # Generación de requirements.txt

```


## Flujo del proyecto

```sh
## Para proyectos (to_create_project)
pymain -> pystart -> pystartproject -> pygenerate

## Para modulos (to_create_module_crud)
pymain -> pystart -> pystartmodule -> pystandard -> pygenerate
```




