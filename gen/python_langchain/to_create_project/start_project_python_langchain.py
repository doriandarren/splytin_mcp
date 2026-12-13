import os
from dotenv import load_dotenv
from gen.python_langchain.to_create_project.llm.python_langchain_ollama_client import PythonLangchainOllamaClient
from gen.python_langchain.to_create_project.llm.python_langchain_ollama_init import PythonLangchainOllamaInit
from gen.python_langchain.to_create_project.llm.python_langchain_ollama_vision import PythonLangchainOllamaVision
from gen.python_langchain.to_create_project.helpers.python_langchain_helper_init import PythonLangchainHelperInit
from gen.python_langchain.to_create_project.main.python_langchain_cli import PythonLangchainCli
from gen.python_langchain.to_create_project.main.python_langchain_main_init import PythonLangchainMainInit
from gen.python_langchain.to_create_project.main.python_langchain_start import PythonLangchainStart
from gen.python_langchain.to_create_project.main.python_langchain_todo_md import PythonLangchainTodoMd
from gen.python_langchain.to_create_project.python_langchain_agent_md import PythonLangchainAgentMd
from gen.python_langchain.to_create_project.python_langchain_by_command_line import PythonLangchainByCommandLine
from gen.python_langchain.to_create_project.python_langchain_env import PythonLangchainEnv
from gen.python_langchain.to_create_project.python_langchain_gitignore import PythonLangchainGitignore
from gen.python_langchain.to_create_project.helpers.python_langchain_helper_print import PythonLangchainHelperPrint
from gen.python_langchain.to_create_project.helpers.python_langchain_helper_agent_tools import PythonLangchainHelperAgentTools
from gen.python_langchain.to_create_project.python_langchain_install_package import PythonLangchainInstallPackage
from gen.python_langchain.to_create_project.python_langchain_prompts import PythonLangchainPrompts
from gen.python_langchain.to_create_project.python_langchain_readme import PythonLangchainReadme
from gen.python_langchain.to_create_project.python_langchain_repository import PythonLangchainRepository
from gen.python_langchain.to_create_project.python_langchain_requirements import PythonLangchainRequirements
from gen.python_langchain.to_create_project.python_langchain_setting import PythonLangchainSetting
from gen.python_langchain.to_create_project.python_langchain_storage import PythonLangchainStorage
from gen.python_langchain.to_create_project.tools.python_langchain_tools import PythonLangchainTools
from helpers.helper_menu import HelperMenu
from helpers.helper_print import HelperPrint


load_dotenv()


class StartProjectPythonLangchain:
    def invoke(self):
        # Defaults
        default_main_singular_app = 'main'
        default_main_plural_app = 'main'
        
        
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
            f"Módulo Singular",
            default_main_singular_app
        )
        
        main_plural_app = HelperPrint.input_with_validation(
            f"Múdulo Plural",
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


        #=====================================
        # Command Line
        #=====================================
        obj = PythonLangchainByCommandLine()
        venv_python = obj.invoke(full_path)
        
        
        #=====================================
        # Package
        #=====================================
        obj = PythonLangchainInstallPackage()
        obj.invoke(full_path, venv_python)
        
        
        #=====================================
        # Readme.md
        #=====================================
        obj = PythonLangchainReadme()
        obj.invoke(full_path, project_name, plural_name_snake)
        
        
        
        #=====================================
        # Env
        #=====================================
        obj = PythonLangchainEnv()
        obj.invoke(full_path, plural_name_snake)
        
        
        
        #=====================================
        # Agent.md
        #=====================================
        obj = PythonLangchainAgentMd()
        obj.invoke(full_path)
        
        
        
        #=====================================
        # Main - cli - start
        #=====================================
        # Init
        obj = PythonLangchainMainInit()
        obj.invoke(full_path, plural_name_snake)
        
        # Cli
        obj = PythonLangchainCli()
        obj.invoke(
            full_path,
            singular_name,
            plural_name,
            singular_first_camel,
            plural_first_camel,
            singular_name_snake,
            plural_name_snake
        )
        
        # Start
        obj = PythonLangchainStart()
        obj.invoke(
            full_path,
            singular_name,
            plural_name,
            singular_first_camel,
            plural_first_camel,
            singular_name_snake,
            plural_name_snake
        )
        
        # TOODO Md
        obj = PythonLangchainTodoMd()
        obj.invoke(
            full_path,
            singular_name,
            plural_name,
            singular_first_camel,
            plural_first_camel,
            singular_name_snake,
            plural_name_snake
        )
        
        
        
        
        
        #=====================================
        # Settings
        #=====================================
        obj = PythonLangchainSetting()
        obj.invoke(
            full_path,
            singular_name,
            plural_name,
            singular_first_camel,
            plural_first_camel,
            singular_name_snake,
            plural_name_snake
        )
        
        
        
        #=====================================
        # llm
        #=====================================
        
        obj = PythonLangchainOllamaInit()
        obj.invoke(full_path, plural_name_snake)
        
        # Ollama Client
        obj = PythonLangchainOllamaClient()
        obj.invoke(
            full_path,
            singular_name,
            plural_name,
            singular_first_camel,
            plural_first_camel,
            singular_name_snake,
            plural_name_snake
        )
        
        # Ollama Vision
        obj = PythonLangchainOllamaVision()
        obj.invoke(
            full_path,
            singular_name,
            plural_name,
            singular_first_camel,
            plural_first_camel,
            singular_name_snake,
            plural_name_snake
        )
        
        
        
        #=====================================
        # Prompt
        #=====================================
        obj = PythonLangchainPrompts()
        obj.invoke(
            full_path,
            singular_name,
            plural_name,
            singular_first_camel,
            plural_first_camel,
            singular_name_snake,
            plural_name_snake
        )
        
        
        #=====================================
        # Storage
        #=====================================
        obj = PythonLangchainStorage()
        obj.invoke(full_path, plural_name_snake)
        
        
        
         
        #=====================================
        # Tools
        #=====================================
        obj = PythonLangchainTools()
        obj.invoke(
            full_path,
            singular_name,
            plural_name,
            singular_first_camel,
            plural_first_camel,
            singular_name_snake,
            plural_name_snake
        )
        
        
        
        #=====================================
        # GitIgnore
        #=====================================
        obj = PythonLangchainGitignore()
        obj.invoke(full_path)
        
        
        
        #=====================================
        # Repository
        #=====================================
        obj = PythonLangchainRepository()
        obj.invoke(full_path, plural_name_snake)
        
        
        
        
        #=====================================
        # Helpers
        #=====================================
        # Helper Init
        obj = PythonLangchainHelperInit()
        obj.invoke(full_path, plural_name_snake)
        
        # HelperPrint
        obj = PythonLangchainHelperPrint()
        obj.invoke(full_path, plural_name_snake)
        
        # Helper Agent Tools
        obj = PythonLangchainHelperAgentTools()
        obj.invoke(full_path, plural_name_snake)
        
        
        
        #=====================================
        # Requirements
        #=====================================
        obj = PythonLangchainRequirements()
        obj.invoke(full_path, venv_python)
        
        
        HelperMenu.pause()

