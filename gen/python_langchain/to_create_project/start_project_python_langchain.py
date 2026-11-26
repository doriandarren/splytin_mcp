import os
from dotenv import load_dotenv
from gen.python_django.helpers.helper_dj_virtual_env import HelperDjVirtualEnv
from gen.python_langchain.to_create_project.python_langchain_main import PythonLangchainMain
from helpers.helper_menu import pause
from helpers.helper_print import camel_to_kebab, camel_to_snake, input_with_validation

load_dotenv()


class StartProjectPythonLangchain:
    def invoke(self):
        # Defaults
        default_path = os.getenv("DEFAULT_PATH_PROJECT_PYTHON_LANGCHAIN")
        default_name = os.getenv("DEFAULT_PROJECT_NAME_PYTHON_LANGCHAIN")

        # Inputs
        project_name = input_with_validation(
            f"Nombre del proyecto",
            default_name
        )
        project_path = input_with_validation(
            f"Ruta del proyecto",
            default_path
        )
        
        main_app = input_with_validation(
            f"Nombre del proyecto",
            default_name
        )

        # Join Full Path
        full_path = f"{project_path}/{project_name}"
        
        
        
        
        
        # Convertir nombres
        singular_name_kebab = camel_to_kebab(singular_name)
        plural_name_kebab = camel_to_kebab(plural_name)
        singular_name_snake = camel_to_snake(singular_name)
        plural_name_snake = camel_to_snake(plural_name)

        ## Project Name
        temp_name = os.path.basename(full_path.rstrip(os.sep))
        project_name = normalize_project_name(temp_name)


        # Camel (para services)
        singular_first_camel = singular_name[:1].lower() + singular_name[1:]
        plural_first_camel = plural_name[:1].lower() + plural_name[1:]


        # Load virtualenv
        venv_python = HelperDjVirtualEnv.get_venv_python(full_path)
        manage_py_path = os.path.join(full_path, "manage.py")
        
        
        
        
        
        # TODO llamadas a las funciones
        # obj = PythonLangchainByCommandLine()
        # obj.invoke(full_path)
        
        
        obj = PythonLangchainMain()
        obj.invoke(full_path, main_app)

        pause()