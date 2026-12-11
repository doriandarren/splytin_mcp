import os
from helpers.helper_file import HelperFile


class PythonLangchainUpdatePdf:

    def invoke(self, full_path, plural_name_snake):
        """
        Genera el archivo update_pdf.py.
        """

        folder_path = os.path.join(full_path, plural_name_snake, "tools", "pdf")

        content = r'''from pathlib import Path

import pymupdf
from langchain_core.tools import BaseTool, StructuredTool

from __PLURAL_NAME_SNAKE__.helpers.helper_pdf import HelperPdf

from typing import Literal


class UpdatePdf:

    def invoke(
        self,
        path: str,
        output_path: str,
        action: Literal["append_text", "add_note", "remove_pages"],
        content: str = "",
        title: str = "",
        page: int = 1,
        pages: list[int] | None = None,
    ) -> str:
        """Añade contenido, notas o elimina páginas de una copia."""
        try:
            output = HelperPdf.output_file(output_path)
            with HelperPdf.open_pdf(path) as document:
                if action == "append_text":
                    with HelperPdf.text_document(title, content) as extra:
                        document.insert_pdf(extra)
                elif action == "add_note":
                    if not content.strip() or len(content) > 10000:
                        raise ValueError("La nota debe tener entre 1 y 10000 caracteres.")
                    index = HelperPdf.page_indices([page], document.page_count)[0]
                    target = document[index]
                    target.add_text_annot(pymupdf.Point(24, 24), content)
                elif action == "remove_pages":
                    removed = set(HelperPdf.page_indices(pages or [], document.page_count))
                    retained = [i for i in range(document.page_count) if i not in removed]
                    if not retained:
                        raise ValueError("No se pueden eliminar todas las páginas.")
                    document.select(retained)
                else:
                    raise ValueError("Operación de actualización desconocida.")
                HelperPdf.save_pdf(document, output, garbage=3, deflate=True)
                total = document.page_count
            return f"PDF actualizado (original conservado): {output}\nPáginas: {total}"
        except Exception as error:
            return HelperPdf.report_error("update_pdf", error)

    def as_langchain_tool(self) -> BaseTool:
        return StructuredTool.from_function(
            func=self.invoke,
            name='update_pdf',
            description='Modifica un PDF creando una copia nueva (output_path obligatorio y distinto del original). action: append_text añade páginas de texto; add_note añade una anotación en page (desde 1); remove_pages quita las páginas indicadas en pages de la copia. No permite sustituir párrafos existentes ni sobrescribir el original.',
        )
'''

        content = content.replace(
            "__PLURAL_NAME_SNAKE__",
            plural_name_snake,
        )

        # Crear el archivo
        HelperFile.write(
            folder_path=folder_path,
            file_name="update_pdf.py",
            content=content,
        )
