# Splytin MCP

## 1. Contexto y objetivo

Splytin MCP es una plataforma modular desarrollada en Python para automatizar, estandarizar y acelerar el desarrollo de software.

Su objetivo principal es generar proyectos base funcionales, configurados y preparados para continuar su desarrollo, independientemente del lenguaje, framework o tecnología utilizada.

No se limita a generar código. También permite crear módulos, automatizar configuraciones, instalar dependencias, trabajar con bases de datos, importar y exportar diagramas compatibles con diagrams.net y desarrollar herramientas e integraciones de inteligencia artificial.

El proyecto está en constante evolución y debe permitir incorporar nuevas tecnologías y funcionalidades sin modificar innecesariamente su arquitectura existente.

## 2. Arquitectura

- `cli.py`: punto de entrada para la interfaz de línea de comandos.
- `mcp_server.py`: punto de entrada del servidor MCP.
- `gen/`: generadores y funcionalidades organizados por tecnología o dominio.
- `helpers/`: funciones y clases auxiliares compartidas.
- `resources/`: recursos comunes del proyecto.
- `tests/`: pruebas y validaciones.
- `_generated/`: resultados generados, cuando corresponda.
- `.env` y `.env.example`: configuración del entorno.

Cada dominio puede disponer de un archivo `main_*.py`, archivos `start_*.py` para coordinar procesos, archivos `standard_*.py` para definir estructuras comunes, generadores específicos y helpers propios, según sus necesidades.

### 2.1. Estructura de referencia de un módulo

```text
gen/
└── module/
    ├── __init__.py
    ├── main_module.py
    ├── helpers/
    │   ├── __init__.py
    │   └── helper_module.py
    ├── to_create_project/
    │   ├── __init__.py
    │   ├── start_project_module.py
    │   ├── generate_configuration.py
    │   ├── generate_dependencies.py
    │   ├── generate_files.py
    │   ├── modules/
    │   ├── shared/
    │   └── updates/
    ├── to_create_module_crud/
    │   ├── __init__.py
    │   ├── start_module_crud.py
    │   ├── standard_module_crud.py
    │   ├── helpers/
    │   └── generate_*.py
    └── to_<action>/
        ├── __init__.py
        ├── start_*.py
        └── generate_*.py
```

- `main_*.py`: entrada del módulo y selección de operaciones.
- `to_*`: carpetas organizadas por acción o proceso.
- `start_*.py`: coordinación de la ejecución y de los generadores.
- `standard_*.py`: definición de estructuras y criterios comunes de generación.
- `generate_*.py`: generación de archivos, componentes o configuraciones específicas.
- `helpers/`: lógica auxiliar reutilizable, global o específica del módulo o proceso.
- `modules/`, `shared/`, `updates/`: agrupaciones internas por responsabilidad cuando el proceso lo requiera.

Cada proceso debe poder evolucionar de forma independiente. Los generadores deben dividirse por responsabilidad y agruparse en subcarpetas cuando su complejidad lo justifique.

Esta estructura es orientativa, no obligatoria. `module` representa cualquier tecnología o dominio. Las acciones, nombres y carpetas se adaptan a cada caso, respetando los patrones existentes y sin crear estructuras vacías innecesarias.

## 3. Filosofía de desarrollo

- Priorizar la simplicidad, modularidad, reutilización y mantenibilidad.
- Separar responsabilidades y evitar duplicar código.
- Generar proyectos base completos y funcionales, no simples ejemplos de código.
- Automatizar tareas repetitivas de instalación, configuración y generación.
- Respetar las convenciones y buenas prácticas de cada tecnología.
- Diseñar funcionalidades extensibles sin introducir abstracciones innecesarias.
- Mantener la compatibilidad con los generadores y funcionalidades existentes.

## 4. Instrucciones para el agente

- Antes de implementar una funcionalidad, revisar los módulos existentes y seguir sus patrones de arquitectura, nomenclatura y ejecución.
- Priorizar clases con un método `invoke()` cuando corresponda al patrón existente.
- Reutilizar los helpers compartidos y mantener los específicos dentro de su dominio.
- Separar la interacción con el usuario, la coordinación de procesos y la lógica de generación.
- Mantener los nombres de archivos, clases, métodos y variables en inglés, siguiendo las convenciones existentes.
- Utilizar variables de entorno para credenciales y configuraciones sensibles. Nunca exponer secretos.
- Evitar sobrescribir archivos existentes o realizar operaciones destructivas sin autorización.
- No modificar funcionalidades ajenas a la tarea ni introducir dependencias innecesarias.
- Validar tanto el generador como los archivos generados cuando sea posible e indicar las comprobaciones que no se hayan podido realizar.
- Entregar soluciones completas, funcionales y coherentes con el proyecto.

La estructura actual es una referencia evolutiva, no una lista cerrada de funcionalidades. Los nuevos módulos deben integrarse de forma natural siguiendo esta filosofía.
