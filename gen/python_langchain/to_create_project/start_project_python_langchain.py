import os
from dotenv import load_dotenv
from gen.python_django.helpers.helper_dj_virtual_env import HelperDjVirtualEnv
from gen.python_langchain.to_create_project.python_langchain_main import PythonLangchainMain
from helpers.helper_menu import pause
from helpers.helper_print import HelperPrint
from helpers.helper_string import HelperString

load_dotenv()


class StartProjectPythonLangchain:
    def invoke(self):
        # Defaults
        default_main_singular_app = 'src'
        default_main_plural_app = 'srcs'
        
        
        default_path = os.getenv("DEFAULT_PATH_PROJECT_PYTHON_LANGCHAIN")
        default_name = os.getenv("DEFAULT_PROJECT_NAME_PYTHON_LANGCHAIN")

        # Inputs
        project_name = HelperPrint.input_with_validation(
            f"Nombre del proyecto",
            default_name
        )
        project_path = HelperPrint.input_with_validation(
            f"Ruta del proyecto",
            default_path
        )
        
        main_singular_app = HelperPrint.input_with_validation(
            f"Nombre Múdulo",
            default_main_singular_app
        )
        
        main_plural_app = HelperPrint.input_with_validation(
            f"Nombre Múdulo",
            default_main_plural_app
        )

        # Join Full Path
        full_path = f"{project_path}/{project_name}"
        
        
        singular_name = main_singular_app[:1].upper() + main_singular_app[1:]
        plural_name = main_plural_app[:1].upper() + main_plural_app[1:]
        
        singular_first_camel = main_singular_app[:1].upper() + main_singular_app[1:]
        plural_first_camel = main_plural_app[:1].upper() + main_plural_app[1:]
        
        singular_name_snake = HelperPrint.camel_to_snake(singular_name)
        plural_name_snake = HelperPrint.camel_to_snake(plural_name)

        # Load virtualenv
        # venv_python = HelperDjVirtualEnv.get_venv_python(full_path)
        # manage_py_path = os.path.join(full_path, "manage.py")
        
        
        # TODO llamadas a las funciones
        # obj = PythonLangchainByCommandLine()
        # obj.invoke(full_path)
        
        
        obj = PythonLangchainMain()
        obj.invoke(
            full_path, 
            singular_name, 
            plural_name, 
            singular_first_camel, 
            plural_first_camel,
            singular_name_snake,
            plural_name_snake
        )

        pause()
        

