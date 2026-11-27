import os
from helpers.helper_file import HelperFile


class PythonLangchainMain:
    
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
        self.create_init(full_path, plural_name_snake)
        
        self.create_cli(
            full_path, 
            singular_name, 
            plural_name, 
            singular_first_camel, 
            plural_first_camel, 
            singular_name_snake, 
            plural_name_snake
        )
        
        self.create_start(
            full_path, 
            singular_name, 
            plural_name, 
            singular_first_camel, 
            plural_first_camel, 
            singular_name_snake, 
            plural_name_snake
        )
        
        self.create_todo_md(
            full_path, 
            singular_name, 
            plural_name, 
            singular_first_camel, 
            plural_first_camel, 
            singular_name_snake, 
            plural_name_snake
        )
    



    def create_init(self, full_path, plural_name_snake):
        """
        Genera el archivo.
        """

        folder_path = os.path.join(full_path, plural_name_snake)

        content = r''''''

        # Crear el archivo
        HelperFile.write(
            folder_path=folder_path,
            file_name="__init__.py",
            content=content
        )
        
        
    
    
    def create_cli(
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

        folder_path = os.path.join(full_path, plural_name_snake)

        content = f'''# {plural_name_snake}/cli.py
from {plural_name_snake}.{singular_name_snake}_start import {singular_name}Start

class Cli:

    def invoke(self):
        """
        Genera el archivo.
        """
        obj = {singular_name}Start()
        obj.invoke()


if __name__ == '__main__':
    obj = Cli()
    obj.invoke()'''

        # Crear el archivo
        HelperFile.write(
            folder_path=folder_path,
            file_name=f"cli.py",
            content=content
        )
        
    
        
    def create_start(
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

        folder_path = os.path.join(full_path, plural_name_snake)

        content = f'''# {plural_name_snake}/{singular_name_snake}_start.py
from {plural_name_snake}.config.settings import Settings
from {plural_name_snake}.llm.ollama_client import OllamaClient
from {plural_name_snake}.prompts.chat_prompt import ChatPrompt


class {singular_name}Start:

    def invoke(self):
        """
        Inicia la ejecución del módulo de IA.
        """

        try:

            settings = Settings()

            print(f"Modelo: {{settings.model}}")
            print("Escribe 'exit' para salir.")
            print("Escribe 'clear' para limpiar el historial.")

            prompt = ChatPrompt.invoke()

            client = OllamaClient()

            while True:

                question = input("\\nUsuario: ").strip()

                if not question:
                    continue

                if question.lower() == "exit":
                    break

                if question.lower() == "clear":
                    client.clear_history()
                    print("Historial eliminado.")
                    continue

                response = client.invoke(
                    prompt=prompt,
                    question=question
                )

                print(f"\\nIA: {{response}}")

        except Exception as e:

            print(f"Error: {{e}}")

'''

        # Crear el archivo
        HelperFile.write(
            folder_path=folder_path,
            file_name=f"{singular_name_snake}_start.py",
            content=content
        )
        
    
        
    def create_todo_md(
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

        folder_path = os.path.join(full_path, plural_name_snake)

        content = f'''
# Run

```sh

python -m {plural_name_snake}.cli

```

'''

        # Crear el archivo
        HelperFile.write(
            folder_path=folder_path,
            file_name="todo.md",
            content=content
        )