import sys
import os

sys.path.append(os.path.abspath(os.path.join(os.path.dirname(__file__), '..')))

from dotenv import load_dotenv
from helpers.helper_menu import clear_screen, pause
from helpers.helper_print import HelperPrint
from gen.databases.to_list.list_tables import ListTables
from gen.databases.to_generate.generate_tables_columns import list_tables_and_columns_and_generate


load_dotenv()


class MainDatabase:
    
    def invoke(self):

        HelperPrint.print_header("DATABASE")

        database_default = "api_splytin"
        username = os.getenv("DATABASE_USER", "")
        password = os.getenv("DATABASE_LOCAL_PASSWORD", "")
        
        port = 3306

        generator_type = HelperPrint.input_with_validation("[1]Listar | [2]Generar: ")
        database_name = HelperPrint.input_with_validation("Nombre Basedatos", default_value=database_default)
        input_tables = input("Nombre Tablas [separado por espacio | Todos defecto]: ")
        HelperPrint.print_header_list()



        # Convertir input_tables en lista, aunque sea un solo elemento
        input_tables = input_tables.split() if input_tables else []
        
        
        


        if generator_type.lower() == '1':
            obj = ListTables()
            obj.invoke(
                "127.0.0.1",
                username,
                password,
                database_name,
                port,
                input_tables
            )


        if generator_type.lower() == '2':
            list_tables_and_columns_and_generate(
                "127.0.0.1",
                username,
                password,
                database_name,
                port,
                input_tables
            )

        pause()