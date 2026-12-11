import os
from helpers.helper_file import HelperFile


class PythonLangchainReadImage:

    def invoke(self, full_path, plural_name_snake):
        """
        Genera el archivo.
        """

        folder_path = os.path.join(full_path, plural_name_snake, "tools", "images")

        content = r'''from pathlib import Path

from langchain_core.tools import (
    BaseTool,
    StructuredTool,
)

from main.llm.ollama_vision import OllamaVision
from main.helpers.helper_print import HelperPrint


class ReadImage:

    def __init__(self):

        self.vision: OllamaVision | None = None

    def invoke(
        self,
        path: str,
        question: str = "Describe detalladamente esta imagen.",
    ) -> str:
        """
        Analiza una imagen mediante un modelo de visión.

        Args:
            path: Ruta de la imagen.
            question: Pregunta relacionada con la imagen.
        """

        image_path = Path(path).expanduser().resolve()

        try:

            # Restringir acceso al proyecto actual
            project_path = Path.cwd().resolve()

            if not image_path.is_relative_to(project_path):

                return (
                    "Error: la imagen se encuentra fuera "
                    "del directorio permitido del proyecto."
                )

            # Inicializar modelo únicamente cuando sea necesario
            if self.vision is None:

                self.vision = OllamaVision()

            HelperPrint.print_debug(
                f"[ReadImage] Modelo: {self.vision.model}"
            )

            HelperPrint.print_debug(
                f"[ReadImage] Imagen: {image_path}"
            )

            # Analizar imagen
            response = self.vision.invoke(
                path=image_path,
                question=question,
            )

            if not response.strip():

                return (
                    "Error: el modelo de visión "
                    "no devolvió ningún resultado."
                )

            return response

        except Exception as e:

            error = f"Error analizando imagen: {e}"

            HelperPrint.print_error(error)

            return error

    def as_langchain_tool(self) -> BaseTool:
        """
        Registra la herramienta en LangChain.
        """

        return StructuredTool.from_function(
            func=self.invoke,
            name="read_image",
            description=(
                "Analiza imágenes utilizando un modelo "
                "especializado en visión artificial. "
                "Permite describir fotografías, interpretar "
                "capturas de pantalla, leer texto mediante OCR, "
                "analizar gráficos, interfaces y documentos "
                "en formato de imagen. "
                "Utiliza esta herramienta cuando el usuario "
                "solicite interpretar una imagen. "
                "Recibe la ruta del archivo y una pregunta "
                "específica sobre su contenido. "
                "Admite JPG, JPEG, PNG y WEBP."
            ),
        )
        
'''

        # Crear el archivo
        HelperFile.write(
            folder_path=folder_path,
            file_name="read_image.py",
            content=content
        )