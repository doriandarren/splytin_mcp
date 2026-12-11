import os
from helpers.helper_file import HelperFile


class PythonLangchainReadImage:

    def invoke(self, full_path, plural_name_snake):
        """
        Genera el archivo.
        """

        folder_path = os.path.join(full_path, plural_name_snake, "tools", "images")

        content = r'''from pathlib import Path

from __PLURAL_NAME_SNAKE__.tools.tool import Tool
from __PLURAL_NAME_SNAKE__.llm.ollama_vision import OllamaVision
from __PLURAL_NAME_SNAKE__.helpers.helper_print import HelperPrint


class ReadImage(Tool):

    NAME = "read_image"

    DESCRIPTION = (
        "Analiza imágenes utilizando un modelo "
        "especializado en visión artificial. "
        "Permite describir fotografías, interpretar "
        "capturas de pantalla, extraer texto visible, "
        "analizar gráficos, interfaces y documentos "
        "en formato de imagen. "
        "Utiliza esta herramienta cuando el usuario "
        "solicite interpretar una imagen. "
        "Recibe la ruta del archivo y una pregunta "
        "específica sobre su contenido. "
        "Admite JPG, JPEG, PNG, WEBP, AVIF, BMP, TIFF y GIF. "
        "Detecta automáticamente el formato real de la imagen."
    )

    def __init__(
        self,
        working_directory: str | Path | None = None,
    ):

        super().__init__(working_directory)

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

        try:

            # Obtener y validar ruta
            image_path = self.path(path)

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

        except Exception as error:

            message = f"Error analizando imagen: {error}"

            HelperPrint.print_error(message)

            return message
'''

        content = content.replace("__PLURAL_NAME_SNAKE__", plural_name_snake)

        # Crear el archivo
        HelperFile.write(
            folder_path=folder_path,
            file_name="read_image.py",
            content=content
        )