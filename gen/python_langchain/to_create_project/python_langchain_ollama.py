import os
from helpers.helper_file import HelperFile


class PythonLangchainOllama:

    def invoke(
        self,
        full_path,
        singular_name,
        plural_name,
        singular_first_camel,
        plural_first_camel,
        singular_name_snake,
        plural_name_snake
    ):
        
        self.create_init(
            full_path,
            singular_name,
            plural_name,
            singular_first_camel,
            plural_first_camel,
            singular_name_snake,
            plural_name_snake
        )


        self.create_setting_py(
            full_path,
            singular_name,
            plural_name,
            singular_first_camel,
            plural_first_camel,
            singular_name_snake,
            plural_name_snake
        )
        
        
    
    
    def create_init(
        self,
        full_path,
        singular_name,
        plural_name,
        singular_first_camel,
        plural_first_camel,
        singular_name_snake,
        plural_name_snake
    ):
        """
        Genera el archivo.
        """

        folder_path = os.path.join(full_path, plural_name_snake, "llm")

        content = r''''''

        # Crear el archivo
        HelperFile.write(
            folder_path=folder_path,
            file_name="__init__.py",
            content=content
        )





    def create_setting_py(
        self,
        full_path,
        singular_name,
        plural_name,
        singular_first_camel,
        plural_first_camel,
        singular_name_snake,
        plural_name_snake
    ):
        """
        Genera el archivo.
        """

        folder_path = os.path.join(full_path, plural_name_snake, "llm")

        content = f'''# {plural_name_snake}/prompts/invoice_prompts
from pathlib import Path

from langchain_ollama import ChatOllama
from langchain_core.messages import (
    BaseMessage,
    SystemMessage,
    HumanMessage,
    AIMessage,
    ToolMessage,
)

from {plural_name_snake}.config.settings import Settings
from {plural_name_snake}.helpers.helper_agent_tools import HelperAgentTools


class OllamaClient:

    def __init__(self, model=None, max_rounds: int = 100):
        """
        Inicializa Ollama con herramientas e historial.
        """

        self.settings = Settings()
        self.model = model or self.settings.model
        self.max_rounds = max_rounds
        self.project_path = None

        # Configuración de Ollama
        self.llm = ChatOllama(
            model=self.model,
            base_url=self.settings.base_url,
            temperature=self.settings.temperature,
            num_predict=8192,
            num_ctx=32768,
        )

        # Herramientas disponibles
        self.tools = HelperAgentTools.all()

        # Modelo con herramientas
        self.llm_with_tools = (
            self.llm.bind_tools(self.tools)
            if self.tools
            else self.llm
        )

        # Diccionario de herramientas
        self.tools_map = {{
            tool.name: tool
            for tool in self.tools
        }}

        # Historial
        self.history: list[BaseMessage] = []

    def invoke(self, prompt: str, question: str) -> str:
        """
        Envía una pregunta a Ollama.

        El modelo puede responder directamente o
        ejecutar herramientas cuando sea necesario.
        """

        messages: list[BaseMessage] = [
            SystemMessage(content=prompt),
            *self.history,
            HumanMessage(content=question),
        ]

        # Guardar pregunta actual
        self.history.append(HumanMessage(content=question))

        for round_number in range(1, self.max_rounds + 1):

            print(
                f"\\n[OllamaClient] Ronda "
                f"{{round_number}}/{{self.max_rounds}}"
            )

            try:

                response = self.llm_with_tools.invoke(messages)

            except Exception as e:
                error = f"Error al consultar Ollama: {{e}}"
                print(f"[OllamaClient] {{error}}")
                return error

            # Guardar respuesta en la conversación actual
            messages.append(response)

            # Si no hay herramientas, devolver respuesta
            if not response.tool_calls:

                answer = self._get_text(response.content)

                self.history = messages[1:]

                return answer

            # Ejecutar herramientas solicitadas
            for tool_call in response.tool_calls:

                name = tool_call["name"]
                arguments = tool_call["args"]
                call_id = tool_call["id"]

                print(f"\\n🔧 Ejecutando: {{name}}")
                print(f"📥 Argumentos: {{arguments}}")

                tool = self.tools_map.get(name)

                if tool is None:
                    result = f"Herramienta no disponible: {{name}}"

                else:
                    try:

                        if name in {{
                            "read_file",
                            "write_file",
                            "list_files",
                            "search_file",
                            "glob",
                        }}:
                            arguments = self.resolve_tool_path(arguments)

                        result = tool.invoke(arguments)

                    except Exception as e:
                        result = f"Error ejecutando {{name}}: {{e}}"

                # Limitar información enviada a Ollama
                result_text = str(result)

                max_chars = 12000

                if len(result_text) > max_chars:
                    result_text = (
                        result_text[:max_chars]
                        + "\\n\\n[Resultado truncado. "
                        "Solicita una búsqueda más específica.]"
                    )

                ## TODO para DEBUG y saber el resultado. No borrar
                # print(f"📤 Resultado: {{result}}")

                # Devolver resultado a Ollama
                tool_message = ToolMessage(
                    content=result_text,
                    tool_call_id=str(call_id),
                )

                messages.append(tool_message)

        # Límite de rondas
        self.history = messages[1:]

        return (
            f"Se alcanzó el límite de "
            f"{{self.max_rounds}} rondas."
        )

    @staticmethod
    def _get_text(content) -> str:
        """
        Extrae el texto de la respuesta.
        """

        if isinstance(content, str):
            return content

        if isinstance(content, list):
            return "\\n".join(
                item.get("text", "")
                if isinstance(item, dict)
                else str(item)
                for item in content
            )

        return str(content)

    def resolve_tool_path(self, arguments: dict) -> dict:
        if not self.project_path:
            return arguments

        if "path" not in arguments:
            return arguments

        path = Path(arguments["path"]).expanduser()

        if not path.is_absolute():
            path = Path(self.project_path) / path

        return {{
            **arguments,
            "path": str(path.resolve()),
        }}

    def clear_history(self) -> None:
        """
        Limpia el historial.
        """
        self.history.clear()

    def get_history(self):
        """
        Devuelve el historial.
        """
        return self.history.copy()

    def trim_history(self, max_messages: int = 20) -> None:
        """
        Limita el historial conservando intercambios
        completos de herramientas.
        """

        if max_messages <= 0:
            self.clear_history()
            return

        history = self.history[-max_messages:]

        # Evitar comenzar con respuestas de herramientas
        # o llamadas incompletas.
        while history and not isinstance(
            history[0], HumanMessage
        ):
            history.pop(0)

        self.history = history
'''

            # Crear el archivo
        
        
        HelperFile.write(
            folder_path=folder_path,
            file_name="ollama_client.py",
            content=content
        )