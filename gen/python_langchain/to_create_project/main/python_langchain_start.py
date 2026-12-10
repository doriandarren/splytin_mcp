import os
from helpers.helper_file import HelperFile


class PythonLangchainStart:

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
        """
        Genera el archivo.
        """

        folder_path = os.path.join(full_path, plural_name_snake)

        content = f'''# {plural_name_snake}/{singular_name_snake}_start.py
from pathlib import Path

from {plural_name_snake}.config.settings import Settings
from {plural_name_snake}.llm.ollama_client import OllamaClient
from {plural_name_snake}.prompts.chat_prompt import ChatPrompt
from {plural_name_snake}.helpers.helper_print import HelperPrint

from prompt_toolkit import PromptSession
from prompt_toolkit.history import FileHistory
from prompt_toolkit.auto_suggest import AutoSuggestFromHistory
from prompt_toolkit.styles import Style


class {singular_name}Start:

    COMMANDS = {{
        "help": "Mostrar ayuda",
        "clear": "Eliminar historial de IA",
        "history": "Mostrar historial de IA",
        "cls": "Limpiar pantalla",
        "model": "Mostrar modelo actual",
        "exit": "Salir de la aplicación",
        "quit": "Salir de la aplicación",
        "salir": "Salir de la aplicación",
    }}

    def __init__(self):

        self.settings = Settings()
        self.client = OllamaClient()
        self.prompt = ChatPrompt.invoke()

        # Directorio de almacenamiento
        self.storage_path = (
            Path(__file__).resolve().parent / "storage"
        )

        self.storage_path.mkdir(
            parents=True,
            exist_ok=True,
        )

        # Historial de la terminal
        self.session = PromptSession(
            multiline=True,
            history=FileHistory(
                str(self.storage_path / "cli_history")
            ),
            auto_suggest=AutoSuggestFromHistory(),
            style=Style.from_dict({{
                "prompt": "ansicyan bold",
            }}),
        )

    def invoke(self) -> None:
        """
        Inicia la consola interactiva de inteligencia artificial.
        """

        self.print_header()

        while True:

            try:

                question = self.session.prompt([
                    ("class:prompt", "\\nTú: ")
                ]).strip()

                if not question:
                    continue

                # Salir de la aplicación
                if question.lower() in {{
                    "exit",
                    "quit",
                    "salir",
                }}:
                    break

                # Comandos internos
                if self.handle_command(question):
                    continue

                # Consultar al modelo
                response = self.client.invoke(
                    prompt=self.prompt,
                    question=question,
                )

                # Mostrar respuesta
                HelperPrint.print_ai_response(response)

            except KeyboardInterrupt:

                continue

            except EOFError:

                break

            except Exception as e:

                HelperPrint.print_error(str(e))

        HelperPrint.print_debug(
            "\\nSesión finalizada."
        )

    def print_header(self) -> None:

        HelperPrint.print_ai_header(
            model=self.client.model,
            memory_enabled=self.settings.memory_enabled,
        )

    def handle_command(self, command: str) -> bool:
        """
        Ejecuta comandos internos sin consultar al modelo.
        """

        command = command.lower().strip()

        # Mostrar ayuda
        if command == "help":

            HelperPrint.print_commands(self.COMMANDS)

            return True

        # Limpiar historial de IA
        if command == "clear":

            if self.settings.memory_enabled:

                confirmation = HelperPrint.confirm(
                    "¿Eliminar el historial persistente?"
                )

                if not confirmation:
                    return True

            self.client.clear_history()

            HelperPrint.print_success(
                "Historial de IA eliminado."
            )

            return True

        # Mostrar historial
        if command == "history":

            self.print_history()

            return True

        # Limpiar pantalla
        if command == "cls":

            HelperPrint.clear()

            self.print_header()

            return True

        # Mostrar modelo actual
        if command == "model":

            HelperPrint.print_info(
                f"Modelo: {{self.client.model}}"
            )

            return True

        return False

    def print_history(self) -> None:
        """
        Recupera y muestra el historial disponible.
        """

        history = self.client.get_history()

        if not history:

            HelperPrint.print_warning(
                "No hay conversaciones disponibles."
            )

            return

        HelperPrint.print_header("HISTORIAL")

        HelperPrint.print_info(
            f"Mensajes disponibles: {{len(history)}}"
        )

        for message in history:

            if message.type == "human":

                HelperPrint.print_human_message(
                    str(message.content)
                )

            elif message.type == "ai" and message.content:

                HelperPrint.print_ai_response(
                    str(message.content)
                )

'''

        # Crear el archivo
        HelperFile.write(
            folder_path=folder_path,
            file_name=f"{singular_name_snake}_start.py",
            content=content
        )