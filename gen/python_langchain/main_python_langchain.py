from gen.python_langchain.to_create_project.start_project_python_langchain import StartProjectPythonLangchain
from helpers.helper_print import HelperPrint
from helpers.helper_menu import menu_list, clear_screen


class MainPythonLangchain:

    def invoke(self):
        """Menú principal para generar código (proyectos / módulos)."""

        while True:
            clear_screen()
            HelperPrint.print_header("MainPythonLangchain")

            str_input = menu_list(
                "¿Qué quieres crear?: ",
                [
                    {"name": "Proyecto", "value": "project"},
                    {"name": "Volver", "value": "back"},
                ]
            )

            opt = str_input.strip().lower()

            print(f"Crear un: {str_input} ")

            if opt == 'project':
                obj = StartProjectPythonLangchain()
                obj.invoke()
            elif opt == 'back':
                print("\nVolviendo al menú anterior...\n")
                break

            else:
                print("Opción no reconocida.")