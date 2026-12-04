import os
from dotenv import load_dotenv
from helpers.helper_columns import HelperColumns
from helpers.helper_menu import HelperMenu
from helpers.helper_print import HelperPrint
from gen.react.to_create_module_crud.standard_module_crud_react import standard_module_crud_react


load_dotenv()


def start_module_react():

    opt = [
        ("Route", "route"),
        ("List", "list"),
        ("Create", "create"),
        ("Edit", "edit"),
        ("Barril", "barrel"),
        ("Service", "service"),
    ]

    input_menu_checkbox = HelperMenu.menu_checkbox("Componentes: ", opt)
    
    
    default_path = os.getenv("DEFAULT_PATH_PROJECT_REACT")

    fullt_path = HelperPrint.input_with_validation("Carpeta Proyecto", default_path)
    singular_name = HelperPrint.input_with_validation("Nombre singular", "AgendaUnloading")
    plural_name = HelperPrint.input_with_validation("Nombre plural", "AgendaUnloadings")
    input_columns = HelperPrint.input_with_validation("Columnas: ", "user_id:fk name age:integer description")

    columns = HelperColumns.parse_columns_input(input_columns)
    
    standard_module_crud_react(fullt_path, singular_name, plural_name, columns, input_menu_checkbox)
    
    HelperMenu.pause()