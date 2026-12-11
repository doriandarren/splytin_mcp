import os
from helpers.helper_file import HelperFile


class PythonLangchainExtractPdf:

    def invoke(self, full_path, plural_name_snake):
        """
        Genera el archivo extract_pdf.py.
        """

        folder_path = os.path.join(full_path, plural_name_snake, "tools", "pdf")

        content = r'''from __PLURAL_NAME_SNAKE__.tools.tool import Tool
from __PLURAL_NAME_SNAKE__.helpers.helper_pdf import HelperPdf


class ExtractPdf(Tool):

    NAME = 'extract_pdf'

    DESCRIPTION = (
        'Extrae páginas concretas de un PDF (pages es una lista de números desde 1, en el '
        'orden deseado) y las guarda en output_path como nuevo PDF. No altera el original.'
    )

    def invoke(self, path: str, pages: list[int], output_path: str) -> str:
        """Extrae las páginas indicadas en el orden solicitado."""
        try:
            output = HelperPdf.output_file(self.path(output_path))
            with HelperPdf.open_pdf(self.path(path)) as document:
                indices = HelperPdf.page_indices(pages, document.page_count)
                document.select(indices)
                HelperPdf.save_pdf(document, output, garbage=3, deflate=True)
            return f"Páginas extraídas: {output}\nTotal: {len(indices)}"
        except Exception as error:
            return HelperPdf.report_error(self.NAME, error)
'''

        content = content.replace(
            "__PLURAL_NAME_SNAKE__",
            plural_name_snake,
        )

        # Crear el archivo
        HelperFile.write(
            folder_path=folder_path,
            file_name="extract_pdf.py",
            content=content,
        )
