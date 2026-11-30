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
from dotenv import load_dotenv
from {plural_name_snake}.config.settings import Settings
from {plural_name_snake}.llm.ollama_client import OllamaClient
from {plural_name_snake}.prompts.chat_prompt import ChatPrompt

from prompt_toolkit import PromptSession
from prompt_toolkit.history import InMemoryHistory

from rich.console import Console
from rich.panel import Panel
from rich.markdown import Markdown



# Env
load_dotenv()

class {singular_name}Start:

    def invoke(self):
        """
        Inicia la ejecución del módulo de IA.
        """

        console = Console()

        session = PromptSession(
            multiline=True,
            history=InMemoryHistory(),
        )

        try:

            settings = Settings()

            console.print("[bold cyan]=== Documents IA ===[/bold cyan]")
            console.print(f"Modelo: {{settings.model}}")
            console.print("Escribe 'exit' para salir.")
            console.print("Escribe 'clear' para limpiar el historial.")
            console.print("Enter: nueva línea.")
            console.print("Option (⌥) + Enter: enviar pregunta.")

            prompt = ChatPrompt.invoke()

            client = OllamaClient()

            while True:

                try:

                    question = session.prompt("\\nUsuario: ").strip()

                    if not question:
                        continue

                    if question.lower() == "exit":
                        break

                    if question.lower() == "clear":
                        client.clear_history()
                        console.print("Historial eliminado.", style="yellow")
                        continue

                    response = client.invoke(
                        prompt=prompt,
                        question=question
                    )

                    console.print(
                        Panel(
                            Markdown(str(response)),
                            title="IA",
                            border_style="green",
                        )
                    )

                except KeyboardInterrupt:

                    continue

                except EOFError:

                    break

                except Exception as e:

                    console.print(f"Error: {{e}}", style="red")

        except Exception as e:

            console.print(f"Error: {{e}}", style="red")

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