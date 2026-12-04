import os
from dotenv import load_dotenv
from helpers.helper_menu import HelperMenu
from helpers.helper_print import HelperPrint, dd
from gen.services.generator_services import create_react_project_service


load_dotenv()


def start_project_react():
    
    # Defaults    
    default_name = os.getenv("DEFAULT_PROJECT_NAME_REACT")
    default_path = os.getenv("DEFAULT_PATH_PROJECT_REACT")

    # Inputs
    project_name = HelperPrint.input_with_validation(
        f"Nombre del proyecto",
        default_name
    )
    project_path = HelperPrint.input_with_validation(
        f"Ruta del proyecto",
        default_path
    )

    result = create_react_project_service(project_name, project_path)

    # Mensaje final
    HelperPrint.print_green(f"¡Proyecto React creado exitosamente en {result['full_path']}!")
    HelperPrint.print_cyan(f"Para empezar: cd {result['full_path']} && npm run dev")
    

    HelperMenu.pause()
