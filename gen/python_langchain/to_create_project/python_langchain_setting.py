import os
from helpers.helper_file import HelperFile


class PythonLangchainSetting:
    
    
    def invoke(
        self,
        full_path,
        singular_name,
        plural_name,
        singular_first_camel,
        plural_first_camel,
        singular_name_snake,
        plural_name_snake
    ):
        self.create_init(
            full_path,
            singular_name,
            plural_name,
            singular_first_camel,
            plural_first_camel,
            singular_name_snake,
            plural_name_snake
        )
        
        
        self.create_setting_py(
            full_path,
            singular_name,
            plural_name,
            singular_first_camel,
            plural_first_camel,
            singular_name_snake,
            plural_name_snake
        )
    
    
    
    
    def create_init(
        self,
        full_path,
        singular_name,
        plural_name,
        singular_first_camel,
        plural_first_camel,
        singular_name_snake,
        plural_name_snake
    ):
        """
        Genera el archivo.
        """
    
        folder_path = os.path.join(full_path, plural_name_snake, "config")
    
        content = r''''''
    
        # Crear el archivo
        HelperFile.write(
            folder_path=folder_path,
            file_name="__init__.py",
            content=content
        )
    
    
    
    

    def create_setting_py(
        self,
        full_path,
        singular_name,
        plural_name,
        singular_first_camel,
        plural_first_camel,
        singular_name_snake,
        plural_name_snake
    ):
        """
        Genera el archivo.
        """

        folder_path = os.path.join(full_path, plural_name_snake, "config")

        content = f'''# {plural_name_snake}/config/settings.py
import os

from dotenv import load_dotenv


class Settings:

    def __init__(self):

        load_dotenv()

        self.base_url = os.getenv(
            "OLLAMA_BASE_URL",
            "http://localhost:11434"
        )

        self.model = os.getenv(
            "OLLAMA_DOCUMENT_MODEL",
            "gemma3:12b"
        )

        self.temperature = float(
            os.getenv("OLLAMA_TEMPERATURE", "0")
        )
'''

        # Crear el archivo
        HelperFile.write(
            folder_path=folder_path,
            file_name="settings.py",
            content=content
        )
        
    