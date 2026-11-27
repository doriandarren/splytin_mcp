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
from typing import Any

from langchain_ollama import ChatOllama
from langchain_core.messages import HumanMessage

from documents.config.settings import Settings
from documents.schemas.invoice import Invoice


class OllamaClient:

    def __init__(self, model: str | None = None):
        """
        Inicializa Ollama para analizar documentos.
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

        self.llm_structured = self.llm.with_structured_output(
            Invoice,
            method="json_schema"
        )

    def invoke(
        self,
        question: str,
        images: list[str]
    ) -> Invoice:
        """
        Envía un documento a Ollama y devuelve
        una respuesta estructurada.
        """

        content: list[str | dict[str, Any]] = [
            {{
                "type": "text",
                "text": question
            }}
        ]

        for image in images:

            content.append({{
                "type": "image_url",
                "image_url": {{
                    "url": image
                }}
            }})

        message = HumanMessage(content=content)

        response = self.llm_structured.invoke([message])

        if not isinstance(response, Invoice):
            raise ValueError("Respuesta de Ollama no válida")

        return response
'''

            # Crear el archivo
        
        
        HelperFile.write(
            folder_path=folder_path,
            file_name="ollama_client.py",
            content=content
        )