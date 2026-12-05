import sys
import os

sys.path.append(os.path.abspath(os.path.join(os.path.dirname(__file__), '..')))

from dotenv import load_dotenv
from helpers.helper_menu import HelperMenu
from helpers.helper_print import HelperPrint, dd
from gen.databases.to_list.database_list_tables import DatabaseListTables
from gen.databases.to_generate.database_generate_tables import DatabaseGenerateTables


load_dotenv()


class MainDatabase:

    def invoke(self):
        """Menú principal para generar código (proyectos / módulos)."""
        
        username = os.getenv("DATABASE_USER", "")
        password = os.getenv("DATABASE_LOCAL_PASSWORD", "")
        port = 3306
        
        

        while True:
            HelperPrint.print_header("Database")

            str_input = HelperMenu.menu_list(
                "¿Qué quieres crear?: ",
                [
                    {"name": "Listar", "value": "list"},
                    {"name": "Generar", "value": "generate"},
                    {"name": "Volver", "value": "back"},
                ]
            )

            opt = str_input.strip().lower()

            print(f"Crear un: {str_input} ")

            if opt == 'list':
                obj = DatabaseListTables()
                obj.invoke(
                    "127.0.0.1",
                    username,
                    password,
                    port,
                )
            elif opt == 'generate':
                obj = DatabaseGenerateTables()
                obj.invoke(
                    "127.0.0.1",
                    username,
                    password,
                    port,
                )
            elif opt == 'back':
                print("\nVolviendo al menú anterior...\n")
                break

            else:
                print("Opción no reconocida.")