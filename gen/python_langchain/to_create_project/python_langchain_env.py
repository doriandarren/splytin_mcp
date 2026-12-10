import os
from helpers.helper_file import HelperFile


class PythonLangchainEnv:
    
    
    def invoke(self, full_path, plural_name_snake):
        self.create_env(full_path, plural_name_snake)
        self.create_env_example(full_path, plural_name_snake)
    

    def create_env(self, full_path, plural_name_snake):
        """
        Genera el archivo.
        """

        folder_path = os.path.join(full_path)

        content = r'''##-------------
# SETTINGS
##-------------
OLLAMA_BASE_URL=http://127.0.0.1:11434
# OLLAMA_BASE_URL=http://192.168.1.100:11434
# OLLAMA_BASE_URL=http://192.168.1.111:11434


##-------------
## MODELS
##-------------
OLLAMA_MODEL=gpt-oss:20b
#OLLAMA_MODEL=llama3:latest
#OLLAMA_MODEL=qwen2.5-coder:7b
#OLLAMA_MODEL=qwen3.5:9b


##-------------
## VISION MODELS
##-------------
OLLAMA_VISION_MODEL=qwen3.5:9b



##-------------
## TEMPERATURE
##-------------
OLLAMA_TEMPERATURE=0

##-----------------------------
## OLLAMA MEMORY
##-----------------------------
OLLAMA_MEMORY_ENABLED=true
OLLAMA_MEMORY_DATABASE=__PLURAL_NAME_SNAKE__/storage/memory.sqlite3
OLLAMA_MEMORY_SESSION_ID=default
OLLAMA_MEMORY_MAX_MESSAGES=50


'''
        content = content.replace("__PLURAL_NAME_SNAKE__", plural_name_snake)

        # Crear el archivo
        HelperFile.write(
            folder_path=folder_path,
            file_name=".env",
            content=content
        )
    
    
    
    
    def create_env_example(self, full_path, plural_name_snake):
        """
        Genera el archivo.
        """

        folder_path = os.path.join(full_path)

        content = r'''##-------------
# SETTINGS
##-------------
OLLAMA_BASE_URL=http://localhost:11434


##-------------
## MODELS
##-------------
OLLAMA_MODEL=gpt-oss:20b
#OLLAMA_MODEL=llama3:latest
#OLLAMA_MODEL=qwen2.5-coder:7b
#OLLAMA_MODEL=qwen3.5:9b


##-------------
## VISION MODELS
##-------------
OLLAMA_VISION_MODEL=qwen3.5:9b



##-------------
## TEMPERATURE
##-------------
OLLAMA_TEMPERATURE=0

##-----------------------------
## OLLAMA MEMORY
##-----------------------------
OLLAMA_MEMORY_ENABLED=true
OLLAMA_MEMORY_DATABASE=__PLURAL_NAME_SNAKE__/storage/memory.sqlite3
OLLAMA_MEMORY_SESSION_ID=default
OLLAMA_MEMORY_MAX_MESSAGES=50

'''
        content = content.replace("__PLURAL_NAME_SNAKE__", plural_name_snake)

        # Crear el archivo
        HelperFile.write(
            folder_path=folder_path,
            file_name=".env.example",
            content=content
        )