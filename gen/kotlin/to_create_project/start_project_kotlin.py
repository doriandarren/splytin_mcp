from helpers.helper_menu import HelperMenu
from helpers.helper_print import HelperPrint


def start_project_kotlin():
    
    # Defaults
    default_path = "/Users/dorian/AndroidStudioProjects"
    default_name = "app-1"

    # Inputs
    project_name = HelperPrint.input_with_validation(
        f"Nombre del proyecto",
        default_name
    )
    project_path = HelperPrint.input_with_validation(
        f"Ruta del proyecto",
        default_path
    )

    # Join Full Path
    full_path = f"{project_path}/{project_name}"
    
    # TODO llamadas a las funciones "generate_"
    # generate_by_command_line(full_path)

    HelperMenu.pause()