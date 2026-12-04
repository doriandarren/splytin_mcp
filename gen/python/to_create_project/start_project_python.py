from helpers.helper_menu import HelperMenu
from helpers.helper_print import HelperPrint


def start_project_python():
    
    # Defaults
    default_path = "/Users/dorian/ReactProjects"
    default_name = "app-1"

    # Inputs
    project_name = HelperPrint.input_with_validation(
        f"Nombre del proyecto (defecto: {default_name}): ",
        default_name
    )
    project_path = HelperPrint.input_with_validation(
        f"Ruta del proyecto (defecto: {default_path}): ",
        default_path
    )

    # Join Full Path
    full_path = f"{project_path}/{project_name}"
    
    # TODO llamadas a las funciones "generate_"
    # generate_by_command_line(full_path)

    HelperMenu.pause()