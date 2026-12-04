import os
from dotenv import load_dotenv
from helpers.helper_menu import HelperMenu
from helpers.helper_print import HelperPrint
from gen.services.generator_services import create_php_project_service


load_dotenv()


def start_project_php():
    
    # Defaults
    default_name = os.getenv("DEFAULT_PROJECT_NAME_PHP")    # EX. api.app1.com
    default_path = os.getenv("DEFAULT_PATH_PROJECT_PHP")    # EX. /Users/dorian/PHPProjects

    # Inputs
    project_name = HelperPrint.input_with_validation(
        f"Nombre del proyecto",
        default_name
    )
    project_path = HelperPrint.input_with_validation(
        f"Ruta del proyecto",
        default_path
    )

    create_php_project_service(project_name, project_path)
    
    HelperMenu.pause()
    
