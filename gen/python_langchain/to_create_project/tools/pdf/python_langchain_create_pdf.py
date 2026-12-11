import os
from helpers.helper_file import HelperFile


class PythonLangchainCreatePdf:

    def invoke(self, full_path, plural_name_snake):
        """
        Genera el archivo create_pdf.py.
        """

        folder_path = os.path.join(full_path, plural_name_snake, "tools", "pdf")

        content = r'''from pathlib import Path

import pymupdf
from langchain_core.tools import BaseTool, StructuredTool

from __PLURAL_NAME_SNAKE__.helpers.helper_pdf import HelperPdf


class CreatePdf:

    def invoke(self, output_path: str, content: str, title: str = "") -> str:
        """Crea un PDF nuevo con texto y título opcional."""
        try:
            output = HelperPdf.output_file(output_path)
            with HelperPdf.text_document(title, content) as document:
                HelperPdf.save_pdf(document, output, garbage=3, deflate=True)
                pages = document.page_count
            return f"PDF creado: {output}\nPáginas: {pages}"
        except Exception as error:
            return HelperPdf.report_error("create_pdf", error)

    def as_langchain_tool(self) -> BaseTool:
        return StructuredTool.from_function(
            func=self.invoke,
            name='create_pdf',
            description='Crea un PDF nuevo desde texto plano, con título opcional y paginación A4. Indica output_path (ruta .pdf) y content (texto completo). No sobrescribe archivos. Devuelve ruta y páginas verificadas.',
        )
'''

        content = content.replace(
            "__PLURAL_NAME_SNAKE__",
            plural_name_snake,
        )

        # Crear el archivo
        HelperFile.write(
            folder_path=folder_path,
            file_name="create_pdf.py",
            content=content,
        )
