import os
from helpers.helper_file import HelperFile


class PythonLangchainImageToPdf:

    def invoke(self, full_path, plural_name_snake):
        """
        Genera el archivo image_to_pdf.py.
        """

        folder_path = os.path.join(full_path, plural_name_snake, "tools", "pdf")

        content = r'''from pathlib import Path

import pymupdf
from langchain_core.tools import BaseTool, StructuredTool

from __PLURAL_NAME_SNAKE__.helpers.helper_pdf import HelperPdf

from io import BytesIO
from PIL import Image, ImageOps


class ImageToPdf:

    def invoke(self, paths: list[str], output_path: str) -> str:
        """Convierte imágenes a un documento PDF de páginas A4."""
        try:
            if not 1 <= len(paths) <= 50:
                raise ValueError("Indica entre 1 y 50 imágenes.")
            output = HelperPdf.output_file(output_path)
            sources = [HelperPdf.input_file(path, pdf=False) for path in paths]
            if sum(source.stat().st_size for source in sources) > HelperPdf.MAX_OUTPUT_BYTES:
                raise ValueError("Las imágenes de entrada superan 200 MiB en total.")
            with pymupdf.open() as document:
                for source in sources:
                    with Image.open(source) as original:
                        if original.width * original.height > 40_000_000:
                            raise ValueError(f"Imagen superior a 40 megapíxeles: {source.name}")
                        original.load()
                        oriented = ImageOps.exif_transpose(original).convert("RGBA")
                        # Componer sobre blanco y preservar proporciones.
                        background = Image.new("RGBA", oriented.size, "white")
                        background.alpha_composite(oriented)
                        rgb = background.convert("RGB")
                        # A4 no requiere mantener imágenes gigantes sin reducción.
                        rgb.thumbnail((2480, 3508), Image.Resampling.LANCZOS)
                        with BytesIO() as buffer:
                            rgb.save(buffer, format="PNG")
                            data = buffer.getvalue()
                    page = document.new_page(width=595, height=842)
                    rect = pymupdf.Rect(36, 36, 559, 806)
                    page.insert_image(rect, stream=data, keep_proportion=True)
                HelperPdf.save_pdf(document, output, garbage=3, deflate=True)
                total = document.page_count
            return f"PDF creado a partir de imágenes: {output}\nPáginas: {total}"
        except Exception as error:
            return HelperPdf.report_error("image_to_pdf", error)

    def as_langchain_tool(self) -> BaseTool:
        return StructuredTool.from_function(
            func=self.invoke,
            name='image_to_pdf',
            description='Convierte una o varias imágenes a un PDF A4 (una página por imagen, en el orden de paths). Pillow detecta el formato real, incluido AVIF si está soportado. Conserva las proporciones, fondo blanco y primer fotograma de imágenes animadas. No realiza OCR. Crea output_path sin sobrescribir.',
        )
'''

        content = content.replace(
            "__PLURAL_NAME_SNAKE__",
            plural_name_snake,
        )

        # Crear el archivo
        HelperFile.write(
            folder_path=folder_path,
            file_name="image_to_pdf.py",
            content=content,
        )
