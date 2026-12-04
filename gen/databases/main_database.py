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
        
        
        database_default = "api_splytin"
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
            
            # database_name = HelperPrint.input_with_validation("Nombre Basedatos", default_value=database_default)
            # input_tables = input("Nombre Tablas [separado por espacio | Todos defecto]: ")
            # HelperPrint.print_header_list()
            
            # Convertir input_tables en lista, aunque sea un solo elemento
            # input_tables = input_tables.split() if input_tables else []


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