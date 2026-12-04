from helpers.helper_columns import HelperColumns
from helpers.helper_menu import HelperMenu
from helpers.helper_print import HelperPrint
from gen.react.to_create_module_single.standard_module_single_react import standard_module_single_react


def start_module_single_react():

    opt = [
        ("Route", "route"),
        ("Página", "single_page"),
        ("Barril", "barrel"),
        ("Service", "service"),
    ]

    input_menu_checkbox = HelperMenu.menu_checkbox("Componentes: ", opt)
    
    # default_path = "/Users/dorian/ReactProjects/app1.com"
    # default_path = "/Users/dorian/ReactProjects/GlobalFleet/erp.globalfleet.es"
    default_path = "/Users/milena/workspaces/workSpaceReact/blog.splytin.com"

    project_path = HelperPrint.input_with_validation("Carpeta Proyecto", default_path)
    singular_name = HelperPrint.input_with_validation("Nombre singular", "AgendaUnloading")
    plural_name = HelperPrint.input_with_validation("Nombre plural", "AgendaUnloadings")
    input_columns = HelperPrint.input_with_validation("Columnas (separdo por espacio)", "user_id:fk name age:integer description")

    columns = HelperColumns.parse_columns_input(input_columns)
    
    standard_module_single_react(project_path, singular_name, plural_name, columns, input_menu_checkbox)
    
