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

from pathlib import Path
from dotenv import load_dotenv


class Settings:

    def __init__(self):

        load_dotenv()

        # Directorio raíz del proyecto
        self.base_dir = Path(__file__).resolve().parents[2]

        # ==================================================
        # OLLAMA
        # ==================================================

        self.base_url = os.getenv(
            "OLLAMA_BASE_URL",
            "http://localhost:11434"
        )

        self.model = os.getenv(
            "OLLAMA_MODEL",
            "llama3:latest"
        )

        self.temperature = float(
            os.getenv("OLLAMA_TEMPERATURE", "0")
        )

        # ==================================================
        # MEMORY
        # ==================================================

        self.memory_enabled = (
            os.getenv(
                "OLLAMA_MEMORY_ENABLED",
                "true"
            ).strip().lower() in ("true", "1", "yes")
        )

        self.memory_database = (
            self.base_dir / os.getenv(
                "OLLAMA_MEMORY_DATABASE",
                "src/storage/memory.sqlite3"
            )
        ).resolve()

        self.memory_session_id = os.getenv(
            "OLLAMA_MEMORY_SESSION_ID",
            "default"
        )

        self.memory_max_messages = int(
            os.getenv(
                "OLLAMA_MEMORY_MAX_MESSAGES",
                "50"
            )
        )

        if self.memory_max_messages < 1:
            raise ValueError(
                "OLLAMA_MEMORY_MAX_MESSAGES debe ser mayor que 0"
            )
            
        
        self.vision_model = os.getenv(
            "OLLAMA_VISION_MODEL",
            "qwen3.5:9b",
        )

'''

        # Crear el archivo
        HelperFile.write(
            folder_path=folder_path,
            file_name="settings.py",
            content=content
        )
        
    