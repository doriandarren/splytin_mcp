import os
from helpers.helper_file import HelperFile


class PythonLangchainAgentMd:

    def invoke(self, full_path):
        """
        Genera el archivo.
        """

        folder_path = os.path.join(full_path)

        content = r'''# Python AI — LangChain + Ollama

## 1. Objetivo

Este proyecto proporciona una arquitectura base, modular y reutilizable para desarrollar aplicaciones de inteligencia artificial utilizando Python, LangChain y Ollama.

La estructura inicial se genera automáticamente mediante `splytin_mcp`.

El objetivo es disponer de una base común que permita desarrollar diferentes proyectos de inteligencia artificial sin tener que crear toda la arquitectura desde cero.

Cada módulo es independiente y puede ampliarse según sus necesidades.

Algunos ejemplos de módulos que se pueden desarrollar son:

- Análisis de documentos y facturas.
- Asistentes conversacionales.
- Agentes de inteligencia artificial.
- Procesamiento de imágenes.
- Generación de contenido.
- Automatización de tareas.
- Búsquedas en Internet.
- Integraciones con servidores MCP.
- Asistentes especializados en programación.

## 2. Tecnologías

| Tecnología | Descripción |
|---|---|
| Python | Lenguaje principal del proyecto. |
| Ollama | Ejecución de modelos de inteligencia artificial. |
| LangChain | Framework para desarrollar aplicaciones de IA. |
| LangChain Ollama | Integración entre LangChain y Ollama. |
| DDGS | Búsquedas en Internet. |
| Python Dotenv | Gestión de variables de entorno. |

## 3. Estructura base

El siguiente ejemplo corresponde a un módulo llamado `documents`:

```text
.
├── documents
│   ├── __init__.py
│   ├── cli.py
│   ├── config
│   │   ├── __init__.py
│   │   └── settings.py
│   ├── document_start.py
│   ├── llm
│   │   ├── __init__.py
│   │   └── ollama_client.py
│   ├── prompts
│   │   ├── __init__.py
│   │   └── chat_prompt.py
│   ├── storage
│   └── todo.md
└── readme.md
```

Esta estructura es genérica y constituye el punto de partida de cualquier módulo.

Los nombres de los archivos y las clases principales se adaptan al nombre del módulo generado.

## 4. Responsabilidades de cada archivo

### `__init__.py`

Identifica el directorio como un paquete Python convencional.

Por defecto, permanece vacío.

### `cli.py`

Es el punto de entrada del módulo.

Su única responsabilidad es instanciar la clase principal y ejecutar su método `invoke()`.

No debe contener lógica de negocio, configuración ni comunicación directa con modelos de inteligencia artificial.

```python
from documents.document_start import DocumentStart


class Cli:

    def invoke(self):
        """
        Inicia el módulo.
        """
        obj = DocumentStart()
        obj.invoke()


if __name__ == '__main__':
    obj = Cli()
    obj.invoke()
```

### `document_start.py`

Es la clase principal del módulo y se encarga de coordinar su funcionamiento.

Sus responsabilidades son:

- Cargar la configuración.
- Preparar los datos de entrada.
- Obtener el prompt.
- Instanciar el cliente de Ollama.
- Ejecutar las consultas.
- Procesar los resultados.
- Gestionar los errores.

La implementación base es:

```python
from documents.config.settings import Settings
from documents.llm.ollama_client import OllamaClient
from documents.prompts.chat_prompt import ChatPrompt


class DocumentStart:

    def invoke(self):
        """
        Inicia la ejecución del módulo de IA.
        """

        try:

            settings = Settings()

            print(f"Modelo: {settings.model}")

            prompt = ChatPrompt.invoke()

            client = OllamaClient()

            response = client.invoke(
                question=prompt
            )

            print(response)

        except Exception as e:

            print(f"Error: {e}")
```

Este archivo se modifica posteriormente según la funcionalidad específica del proyecto.

### `config/settings.py`

Centraliza la configuración del módulo.

Puede contener los siguientes parámetros:

- Modelo de inteligencia artificial.
- Dirección del servidor Ollama.
- Temperatura del modelo.
- Rutas de archivos.
- Variables de entorno.
- Parámetros específicos del módulo.

Los valores de configuración no deben distribuirse innecesariamente por otros archivos.

### `llm/ollama_client.py`

Gestiona la comunicación con Ollama mediante LangChain.

Su responsabilidad es enviar consultas al modelo y devolver las respuestas obtenidas.

La implementación base es:

```python
from langchain_ollama import ChatOllama
from langchain_core.messages import HumanMessage

from documents.config.settings import Settings


class OllamaClient:

    def __init__(self, model: str | None = None):

        self.settings = Settings()
        self.model = model or self.settings.model

        self.llm = ChatOllama(
            model=self.model,
            base_url=self.settings.base_url,
            temperature=self.settings.temperature,
            num_predict=2048,
            num_ctx=8192,
        )

    def invoke(self, question: str):

        message = HumanMessage(content=question)

        response = self.llm.invoke([message])

        return response.content
```

Inicialmente, el cliente es genérico y procesa consultas de texto.

Posteriormente, puede ampliarse para trabajar con:

- Imágenes.
- Respuestas estructuradas.
- Herramientas.
- Historial de conversaciones.
- Agentes.
- Streaming.
- Modelos multimodales.

Estas funcionalidades se incorporarán únicamente cuando sean necesarias.

### `prompts/chat_prompt.py`

Contiene las instrucciones que se proporcionan al modelo de inteligencia artificial.

Los prompts deben mantenerse separados de la lógica de negocio y del cliente de Ollama.

```python
class ChatPrompt:

    @staticmethod
    def invoke() -> str:

        return """
        Eres un asistente de inteligencia artificial.

        Reglas:

        - Responde de forma clara, precisa y concisa.
        - No inventes información.
        - Si desconoces la respuesta, indícalo.
        - Sigue las instrucciones del usuario.
        - Evita información innecesaria.

        Responde en español.
        """
```

Cada módulo puede disponer de varios prompts especializados.

### `storage/`

Directorio destinado al almacenamiento de archivos utilizados por el módulo.

Puede contener:

- Documentos PDF.
- Imágenes.
- Facturas.
- Archivos JSON.
- Archivos CSV.
- Resultados generados.
- Archivos temporales.

No debe contener lógica de programación.

### `todo.md`

Archivo destinado al seguimiento del desarrollo del módulo.

Permite registrar funcionalidades pendientes, errores conocidos, mejoras y decisiones técnicas.

## 5. Flujo de ejecución

El flujo básico de cualquier módulo es:

```text
cli.py
    │
    ▼
document_start.py
    │
    ├── Settings
    │
    ├── ChatPrompt
    │
    └── OllamaClient
            │
            ▼
            Ollama
                │
                ▼
            Respuesta
```

La clase principal coordina los diferentes componentes sin asumir todas sus responsabilidades.

## 6. Instalación de dependencias

Las dependencias básicas del proyecto son:

```bash
python -m pip install --upgrade pip
python -m pip install -U langchain
python -m pip install -U langchain-ollama
python -m pip install -U ddgs
python -m pip install -U python-dotenv
```

Las dependencias adicionales se instalarán únicamente cuando sean necesarias para el módulo.

Ollama debe estar instalado y ejecutándose en un servidor accesible. El modelo configurado también debe estar disponible en dicho servidor.

## 7. Ejecutar un módulo

Desde el directorio raíz del proyecto:

```bash
python -m documents.cli
```

Otros ejemplos:

```bash
python -m videos.cli
python -m unreal.cli
python -m models.cli
python -m ace_step.cli
```

## 8. Ampliación de la arquitectura

La estructura base puede ampliarse incorporando nuevos directorios según las necesidades del proyecto.

| Directorio | Responsabilidad |
|---|---|
| `helpers/` | Funciones auxiliares reutilizables. |
| `schemas/` | Validación y estructura de datos. |
| `agents/` | Agentes de inteligencia artificial. |
| `tools/` | Herramientas disponibles para la IA. |
| `clients/` | Clientes de servicios externos o MCP. |
| `servers/` | Servidores y servicios MCP. |
| `services/` | Servicios especializados y lógica de negocio. |
| `data/` | Datos utilizados por el módulo. |
| `tests/` | Pruebas automatizadas. |
| `queries/` | Consultas específicas. |
| `_generated/` | Archivos generados por el módulo. |

No es obligatorio crear todos estos directorios. Solo deben incorporarse cuando exista una necesidad real.

## 9. Ejemplo práctico: procesamiento de facturas

Partiendo de la estructura base, se quiere desarrollar un módulo que analice facturas mediante un modelo de inteligencia artificial.

El objetivo es leer una factura y extraer los siguientes datos:

- Número de factura.
- Fecha de emisión.
- Nombre del establecimiento emisor.

Para implementar esta funcionalidad, se amplía la estructura inicial:

```text
documents/
├── __init__.py
├── cli.py
├── document_start.py
├── config/
│   ├── __init__.py
│   └── settings.py
├── helpers/
│   ├── __init__.py
│   └── helper_document.py
├── llm/
│   ├── __init__.py
│   └── ollama_client.py
├── prompts/
│   ├── __init__.py
│   ├── chat_prompt.py
│   └── invoice_prompt.py
├── schemas/
│   ├── __init__.py
│   └── invoice.py
├── storage/
│   └── factura.jpeg
└── todo.md
```

### Cambios necesarios

| Archivo | Modificación |
|---|---|
| `cli.py` | No necesita modificaciones. |
| `document_start.py` | Coordinar la lectura y el análisis de facturas. |
| `settings.py` | Configurar la ruta del documento y un modelo compatible con imágenes. |
| `ollama_client.py` | Admitir imágenes y respuestas estructuradas. |
| `helper_document.py` | Leer documentos y preparar imágenes. |
| `invoice_prompt.py` | Definir las instrucciones para extraer los datos. |
| `invoice.py` | Definir y validar los campos de la factura mediante Pydantic. |
| `storage/` | Almacenar las facturas. |

Este ejemplo demuestra cómo ampliar la arquitectura base sin cambiar su filosofía ni su organización.

## 10. Convenciones de programación

Todos los módulos deben mantener las siguientes convenciones:

- Utilizar nombres de archivos en `snake_case`.
- Utilizar nombres de clases en `PascalCase`.
- Utilizar el método `invoke()` como punto principal de ejecución.
- Mantener las clases pequeñas y con responsabilidades claras.
- Centralizar la configuración en `Settings`.
- Separar los prompts de la lógica de negocio.
- Separar la comunicación con Ollama de la lógica principal.
- Utilizar tipado de Python cuando sea necesario.
- Utilizar importaciones absolutas desde el módulo.
- Reutilizar los componentes existentes.
- Evitar dependencias innecesarias.
- Evitar arquitecturas excesivamente complejas.
- Mantener las credenciales fuera del código fuente.
- No modificar otros módulos sin una necesidad justificada.

## 11. Instrucciones para asistentes de inteligencia artificial

Cuando se utilice este README como contexto para desarrollar un módulo con ChatGPT, Claude, Copilot u otro asistente de programación, se deben respetar las siguientes instrucciones:

1. Analizar la estructura existente antes de generar código.
2. Respetar los nombres de archivos, clases y métodos existentes.
3. Mantener la arquitectura base del proyecto.
4. No reorganizar ni refactorizar archivos innecesariamente.
5. No cambiar código que no esté relacionado con la funcionalidad solicitada.
6. Desarrollar las funcionalidades progresivamente, archivo por archivo.
7. Priorizar soluciones sencillas, claras y mantenibles.
8. Reutilizar clases, métodos y helpers existentes.
9. Crear nuevos archivos únicamente cuando sean necesarios.
10. Indicar las dependencias adicionales que deban instalarse.
11. Proporcionar el código completo del archivo que se esté desarrollando.
12. Mantener el método `invoke()` como convención principal.
13. No implementar funcionalidades adicionales que no hayan sido solicitadas.
14. Evitar patrones de diseño complejos cuando una solución sencilla sea suficiente.
15. No avanzar al siguiente archivo hasta que se solicite continuar.

El desarrollo debe realizarse de manera incremental, comprobando el funcionamiento de cada componente antes de incorporar nuevas funcionalidades.

## 12. Filosofía del proyecto

El objetivo no es construir una arquitectura compleja desde el inicio, sino disponer de una base sólida, sencilla y extensible.

Cada módulo debe comenzar con la estructura mínima generada por `splytin_mcp` y evolucionar progresivamente según sus necesidades.

Principios fundamentales:

- Modularidad.
- Simplicidad.
- Reutilización.
- Independencia.
- Escalabilidad.
- Mantenibilidad.
- Separación de responsabilidades.

La arquitectura debe adaptarse al proyecto, no obligar al proyecto a incorporar componentes que no necesita.

'''

        # Crear el archivo
        HelperFile.write(
            folder_path=folder_path,
            file_name="AGENTS.md",
            content=content
        )