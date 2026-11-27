import os
from helpers.helper_file import HelperFile


class PythonLangchainOllama:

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

        folder_path = os.path.join(full_path, plural_name_snake, "llm")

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

        folder_path = os.path.join(full_path, plural_name_snake, "llm")

        content = f'''# {plural_name_snake}/prompts/invoice_prompts
from langchain_ollama import ChatOllama
from langchain_core.messages import (
    BaseMessage,
    SystemMessage,
    HumanMessage,
    AIMessage,
)

from documents.config.settings import Settings


class OllamaClient:

    def __init__(self, model: str | None = None):
        """
        Inicializa Ollama con historial.
        """

        self.settings = Settings()
        self.model = model or self.settings.model

        self.llm = ChatOllama(
            model=self.model,
            base_url=self.settings.base_url,
            temperature=self.settings.temperature,
            num_predict=2048,
            num_ctx=8192,
        )

        self.history: list[BaseMessage] = []


    def invoke(self, prompt: str, question: str) -> str:
        """
        Envía una pregunta a Ollama conservando el historial.
        """

        messages = [
            SystemMessage(content=prompt),
            *self.history,
            HumanMessage(content=question),
        ]

        response = self.llm.invoke(messages)

        self.history.append(
            HumanMessage(content=question)
        )

        self.history.append(
            AIMessage(content=response.content)
        )

        self.trim_history()

        return self._get_text(response.content)


    @staticmethod
    def _get_text(content) -> str:
        """
        Extrae el texto de la respuesta.
        """

        if isinstance(content, str):
            return content

        if isinstance(content, list):
            return "\\n".join(
                item.get("text", "")
                if isinstance(item, dict)
                else str(item)
                for item in content
            )

        return str(content)


    def clear_history(self) -> None:
        """
        Limpia el historial.
        """
        self.history.clear()


    def get_history(self) -> list[BaseMessage]:
        """
        Devuelve el historial.
        """
        return self.history.copy()


    def trim_history(self, max_messages: int = 20) -> None:
        """
        Limita el historial conservando conversaciones completas.
        """

        if max_messages <= 0:
            self.clear_history()
            return

        history = self.history[-max_messages:]

        while history and not isinstance(
            history[0], HumanMessage
        ):
            history.pop(0)

        self.history = history
'''

            # Crear el archivo
        
        
        HelperFile.write(
            folder_path=folder_path,
            file_name="ollama_client.py",
            content=content
        )