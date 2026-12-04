import os
import re
import subprocess
import pprint
import sys
from rich.console import Console
from rich.panel import Panel
from rich.align import Align
from rich.text import Text
from rich import box

from warnings import deprecated



class HelperPrint:
    
    console = Console()

    GREEN = "\033[0;32m"
    CYAN = "\033[0;36m"
    RED = "\033[0;31m"
    NC = "\033[0m"
    
    

    @staticmethod
    def run_command(command, cwd=None):
        """Ejecuta comandos mostrando la salida en tiempo real."""

        try:
            subprocess.run(
                command,
                shell=True,
                check=True,
                cwd=cwd
            )

        except subprocess.CalledProcessError:
            HelperPrint.print_red(
                f"Error ejecutando: {command}"
            )
            raise

    @staticmethod
    def run_command_debug(command, cwd=None):
        """Ejecuta un comando y muestra stdout/stderr SIEMPRE."""

        HelperPrint.print_cyan(f"RUN: {command}")

        result = subprocess.run(
            command,
            shell=True,
            cwd=cwd,
            text=True,
            stdout=subprocess.PIPE,
            stderr=subprocess.PIPE
        )

        HelperPrint.print_cyan(
            f"RETURN CODE: {result.returncode}"
        )

        HelperPrint.print_cyan("----- STDOUT -----")
        print(result.stdout or "(vacío)")

        HelperPrint.print_red("----- STDERR -----")
        print(result.stderr or "(vacío)")

        if result.returncode != 0:
            raise subprocess.CalledProcessError(
                result.returncode,
                command,
                result.stdout,
                result.stderr
            )

        return result.stdout

    @staticmethod
    def create_folder(path):
        """Crea una carpeta si no existe."""

        if not os.path.exists(path):

            os.makedirs(path)

            HelperPrint.print_green(
                f"Carpeta creada: {path}"
            )

        else:

            HelperPrint.print_cyan(
                f"Carpeta ya existe: {path}"
            )

    @staticmethod
    def camel_to_kebab(name):
        """Convierte CamelCase a kebab-case."""

        return re.sub(
            r'(?<!^)(?=[A-Z])', '-', name
        ).lower()

    @staticmethod
    def camel_to_snake(name):
        """Convierte CamelCase a snake_case."""

        return re.sub(
            r'(?<!^)(?=[A-Z])', '_', name
        ).lower()

    @staticmethod
    def camel_to_first_letter_lower(name):
        """Convierte la primera letra a minúscula."""

        return name[:1].lower() + name[1:]

    @staticmethod
    def input_with_validation(prompt, default_value=None):
        """Maneja input con validación y valores por defecto."""

        while True:

            if default_value:

                user_input = input(
                    f"{prompt} [{default_value}]: "
                ).strip()

                if user_input:
                    return user_input

                return default_value

            else:

                user_input = input(
                    f"{prompt}"
                ).strip()

                if user_input:
                    return user_input

                print(
                    "La entrada no puede estar en blanco. "
                    "Por favor, inténtalo de nuevo."
                )

    @staticmethod
    def capitalize_camel_case(name):

        return ''.join(
            word.capitalize()
            for word in name.split('_')
        )

    @staticmethod
    def dd(data):

        pprint.pprint(data)
        sys.exit()

    @staticmethod
    def print_message(message, color=NC):

        print(
            f"{color}{message}{HelperPrint.NC}"
        )

    @staticmethod
    def print_green(message):

        HelperPrint.print_message(
            message,
            HelperPrint.GREEN
        )

    @staticmethod
    def print_cyan(message):

        HelperPrint.print_message(
            message,
            HelperPrint.CYAN
        )

    @staticmethod
    def print_red(message):

        HelperPrint.print_message(
            message,
            HelperPrint.RED
        )

    @staticmethod
    def print_normal(message):

        HelperPrint.print_message(
            message,
            HelperPrint.NC
        )

    @staticmethod
    def print_header(
        title: str,
        width: int = 70,
        icon: str = "🚀",
        color: str = "cyan",
    ) -> None:
        """Muestra una cabecera centrada y personalizable."""

        HelperPrint.clear_screen()

        content = Text(
            f"{icon} {title}",
            style=f"bold {color}",
        )

        HelperPrint.console.print(
            Panel(
                Align.center(content),
                width=max(width, content.cell_len + 10),
                padding=(1, 2),
                border_style=color,
                box=box.ROUNDED,
            )
        )

    
    @staticmethod
    def clear_screen() -> None:
        """Limpia la pantalla de la terminal."""
        
        HelperPrint.console.clear()
        


    @staticmethod
    def print_header_list():

        print("\n----------------------------------------------------------------")
        print("---------------------   LISTA   --------------------------------")
        print("----------------------------------------------------------------\n")





def dd(data):
    pprint.pprint(data)
    sys.exit()







#@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@
# Deprecated
#@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@


# Colores para mensajes
GREEN = "\033[0;32m"
CYAN  = "\033[0;36m"
RED   = "\033[0;31m"
NC    = "\033[0m"  # Sin color



@deprecated("Utilizar HelperPrint.run_command().")
def run_command(command, cwd=None):
    """Ejecuta comandos mostrando la salida en tiempo real."""

    try:
        subprocess.run(
            command,
            shell=True,
            check=True,
            cwd=cwd
        )

    except subprocess.CalledProcessError as e:
        print_red(f"Error ejecutando: {command}")
        raise



@deprecated("Cambiar a la HelperPrint.run_command_debug()")
def run_command_debug(command, cwd=None):
    """Ejecuta un comando y muestra stdout/stderr SIEMPRE."""
    print_message(f"RUN: {command}", CYAN)

    result = subprocess.run(
        command,
        shell=True,
        cwd=cwd,
        text=True,
        stdout=subprocess.PIPE,
        stderr=subprocess.PIPE
    )

    print_message(f"RETURN CODE: {result.returncode}", CYAN)

    print_message("----- STDOUT -----", CYAN)
    print(result.stdout or "(vacío)")

    print_message("----- STDERR -----", RED)
    print(result.stderr or "(vacío)")

    if result.returncode != 0:
        # No lances excepción todavía si quieres ver el error sin romper el programa:
        raise subprocess.CalledProcessError(result.returncode, command, result.stdout, result.stderr)

    return result.stdout






@deprecated("Cambiar a la HelperPrint.create_folder()")
def create_folder(path):
    """Crea una carpeta si no existe."""
    if not os.path.exists(path):
        os.makedirs(path)
        print_message(f"Carpeta creada: {path}", GREEN)
    else:
        print_message(f"Carpeta ya existe: {path}", CYAN)


@deprecated("Cambiar a la HelperPrint.camel_to_kebab()")
def camel_to_kebab(name):
    """Convierte un string CamelCase a kebab-case."""
    return re.sub(r'(?<!^)(?=[A-Z])', '-', name).lower()


@deprecated("Utilizar HelperPrint.camel_to_snake().")
def camel_to_snake(name):
    """Convierte un string CamelCase a snake_case."""
    return re.sub(r'(?<!^)(?=[A-Z])', '_', name).lower()


@deprecated("Cambiar a la HelperPrint.camel_to_first_letter_lower()")
def camel_to_first_letter_lower(name):
    """Convierte la primera letra de un string a minúscula."""
    return name[0].lower() + name[1:]



@deprecated("Cambiar a la HelperPrint.input_with_validation()")
def input_with_validation(prompt, default_value=None):
    """ 
        Función para manejar input con validación y valores por defecto
    """
    while True:  # Bucle para solicitar una entrada válida
        if default_value:  # Si hay un valor por defecto, se muestra
            user_input = input(f"{prompt} [{default_value}]: ").strip()
            if user_input:  # Si el usuario escribe algo, lo retorna
                return user_input
            return default_value  # Si presiona Enter, usa el valor por defecto
        else:  # Si no hay un valor por defecto
            user_input = input(f"{prompt}").strip()
            if user_input:  # Si el usuario escribe algo, lo retorna
                return user_input
            print("La entrada no puede estar en blanco. Por favor, inténtalo de nuevo.")



@deprecated("Cambiar a la HelperPrint.capitalize_camel_case()")
def capitalize_camel_case(name):
    return ''.join(word.capitalize() for word in name.split('_'))










@deprecated("Cambiar a la HelperPrint.print_message()")
def print_message(message, color=NC):
    print(f"{color}{message}{NC}")
    
@deprecated("Cambiar a la HelperPrint.print_green()")
def print_green(message):
    print_message(message, GREEN)

@deprecated("Cambiar a la HelperPrint.print_cyan()")
def print_cyan(message):
    print_message(message, CYAN)

@deprecated("Cambiar a la HelperPrint.print_red()")
def print_red(message):
    print_message(message, RED)

@deprecated("Cambiar a la HelperPrint.print_normal()")
def print_normal(message):
    print_message(message, NC)


@deprecated("Cambiar a la HelperPrint.print_header()")
def print_header(title, width=50):
    # Asegurarse que el título no sea más largo que el ancho permitido
    clean_title = f"🚀 {title}"
    if len(clean_title) > width - 4:
        width = len(clean_title) + 4

    border = '+' + '-' * (width - 1) + '+'
    empty_line = f"|{' ' * (width - 1)}|"

    # Centrar el título
    padding = (width - 2 - len(clean_title)) // 2
    line = f"|{' ' * padding}{clean_title}{' ' * (width - 2 - len(clean_title) - padding)}|"

    final_box = f"""
{border}
{empty_line}
{line}
{empty_line}
{border}
"""
    print_message(final_box, CYAN)



@deprecated("Cambiar a la HelperPrint.print_header_list()")
def print_header_list():
    print("\n----------------------------------------------------------------")
    print("---------------------   LISTA   --------------------------------")
    print("----------------------------------------------------------------\n")