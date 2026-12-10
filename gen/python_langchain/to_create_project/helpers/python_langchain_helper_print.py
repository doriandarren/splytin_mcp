import os
from helpers.helper_file import HelperFile


class PythonLangchainHelperPrint:

    def invoke(self, full_path, plural_name_snake):
        """
        Genera el archivo.
        """

        folder_path = os.path.join(full_path, plural_name_snake, "helpers")

        content = r'''# __PLURAL_NAME_SNAKE__/helpers/helper_print.py
from rich.console import Console
from rich.panel import Panel
from rich.markdown import Markdown
from rich.table import Table


class HelperPrint:

    console = Console()

    # ==================================================
    # BASIC
    # ==================================================

    @classmethod
    def print(cls, message: str) -> None:

        cls.console.print(
            message,
            markup=False,
        )

    @classmethod
    def print_success(cls, message: str) -> None:

        cls.console.print(
            message,
            style="green",
            markup=False,
        )

    @classmethod
    def print_error(cls, message: str) -> None:

        cls.console.print(
            f"❌ {message}",
            style="red",
            markup=False,
        )

    @classmethod
    def print_warning(cls, message: str) -> None:

        cls.console.print(
            f"⚠️  {message}",
            style="yellow",
            markup=False,
        )

    @classmethod
    def print_info(cls, message: str) -> None:

        cls.console.print(
            message,
            style="cyan",
            markup=False,
        )

    @classmethod
    def print_debug(cls, message: str) -> None:

        cls.console.print(
            message,
            style="dim",
            markup=False,
        )

    @classmethod
    def print_separator(cls) -> None:

        cls.console.rule(style="dim")

    @classmethod
    def clear(cls) -> None:

        cls.console.clear()

    # ==================================================
    # HEADER
    # ==================================================

    @classmethod
    def print_header(cls, title: str) -> None:

        cls.console.print()

        cls.console.rule(
            title,
            style="bold cyan",
        )

        cls.console.print()

    # ==================================================
    # PANEL
    # ==================================================

    @classmethod
    def print_panel(
        cls,
        content: str,
        title: str = "INFO",
        border_style: str = "cyan",
        markdown: bool = True,
    ) -> None:

        body = (
            Markdown(str(content))
            if markdown
            else str(content)
        )

        cls.console.print(
            Panel(
                body,
                title=title,
                border_style=border_style,
            ),
            markup=markdown,
        )

    # ==================================================
    # CONFIRMATION
    # ==================================================

    @classmethod
    def confirm(cls, message: str) -> bool:

        response = cls.console.input(
            f"{message} (s/n): ",
            markup=False,
        ).strip().lower()

        return response in {
            "s",
            "si",
            "sí",
            "y",
            "yes",
        }

    # ==================================================
    # AI
    # ==================================================

    @classmethod
    def print_ai_header(
        cls,
        model: str,
        memory_enabled: bool = False,
        title: str = "AI Assistant",
    ) -> None:

        cls.print_header(title)

        cls.print_info(f"Modelo: {model}")

        cls.console.print(
            "Memoria persistente: "
            + (
                "[green]Activada[/green]"
                if memory_enabled
                else "[yellow]Desactivada[/yellow]"
            )
        )

        cls.console.print()

        cls.print_debug(
            "Enter: nueva línea | "
            "Alt+Enter: enviar | "
            "Ctrl+C: cancelar | "
            "Ctrl+D: salir"
        )

        cls.print_debug(
            "Escribe 'help' para ver los comandos."
        )

    @classmethod
    def print_ai_response(cls, response: str) -> None:

        cls.print_panel(
            content=response,
            title="AI",
            border_style="green",
        )

    @classmethod
    def print_human_message(cls, message: str) -> None:

        cls.print_panel(
            content=message,
            title="Tú",
            border_style="cyan",
            markdown=False,
        )

    @classmethod
    def print_ai_round(
        cls,
        current: int,
        maximum: int,
    ) -> None:

        cls.print_debug(
            f"\n[OllamaClient] Ronda {current}/{maximum}"
        )

    @classmethod
    def print_ai_memory(cls, total: int) -> None:

        cls.print_debug(
            f"[OllamaClient] Memoria cargada: "
            f"{total} mensajes"
        )

    # ==================================================
    # TOOLS
    # ==================================================

    @classmethod
    def print_tool(
        cls,
        name: str,
        arguments: dict,
    ) -> None:

        cls.print_info(f"\n🔧 Ejecutando: {name}")
        cls.print_debug(f"📥 Argumentos: {arguments}")

    @classmethod
    def print_tool_result(cls, result) -> None:

        cls.print_debug(f"📤 Resultado: {result}")

    # ==================================================
    # COMMANDS
    # ==================================================

    @classmethod
    def print_commands(
        cls,
        commands: dict[str, str],
        title: str = "Comandos disponibles",
    ) -> None:

        table = Table(
            title=title,
            border_style="cyan",
        )

        table.add_column(
            "Comando",
            style="cyan",
            no_wrap=True,
        )

        table.add_column("Descripción")

        for command, description in commands.items():

            table.add_row(
                command,
                description,
            )

        cls.console.print(table)

'''

        content = content.replace("__PLURAL_NAME_SNAKE__", plural_name_snake)

        # Crear el archivo
        HelperFile.write(
            folder_path=folder_path,
            file_name="helper_print.py",
            content=content
        )