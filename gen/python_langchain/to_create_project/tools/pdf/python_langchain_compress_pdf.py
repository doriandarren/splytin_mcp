import os
from helpers.helper_file import HelperFile


class PythonLangchainCompressPdf:

    def invoke(self, full_path, plural_name_snake):
        """
        Genera el archivo compress_pdf.py.
        """

        folder_path = os.path.join(full_path, plural_name_snake, "tools", "pdf")

        content = r'''from pathlib import Path

import pymupdf
from langchain_core.tools import BaseTool, StructuredTool

from __PLURAL_NAME_SNAKE__.helpers.helper_pdf import HelperPdf


class CompressPdf:

    def invoke(self, path: str, output_path: str) -> str:
        """Comprime sin reducir deliberadamente la resolución de las imágenes."""
        try:
            source = HelperPdf.input_file(path)
            output = HelperPdf.output_file(output_path)
            before = source.stat().st_size
            with HelperPdf.open_pdf(source) as document:
                HelperPdf.save_pdf(document, output, garbage=4, deflate=True, deflate_images=True, deflate_fonts=True)
            after = output.stat().st_size
            saved = (before - after) / before * 100
            status = f"Reducción: {saved:.2f}%" if after < before else "No se consiguió reducir el tamaño."
            return f"PDF optimizado: {output}\nOriginal: {before} bytes\nResultado: {after} bytes\n{status}"
        except Exception as error:
            return HelperPdf.report_error("compress_pdf", error)

    def as_langchain_tool(self) -> BaseTool:
        return StructuredTool.from_function(
            func=self.invoke,
            name='compress_pdf',
            description='Optimiza la estructura y compresión de flujos PDF sin reducir intencionadamente la resolución de imágenes. Crea output_path y devuelve tamaños reales. No garantiza reducción de tamaño; conserva el original.',
        )
'''

        content = content.replace(
            "__PLURAL_NAME_SNAKE__",
            plural_name_snake,
        )

        # Crear el archivo
        HelperFile.write(
            folder_path=folder_path,
            file_name="compress_pdf.py",
            content=content,
        )
