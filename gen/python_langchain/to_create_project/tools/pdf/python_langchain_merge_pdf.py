import os
from helpers.helper_file import HelperFile


class PythonLangchainMergePdf:

    def invoke(self, full_path, plural_name_snake):
        """
        Genera el archivo merge_pdf.py.
        """

        folder_path = os.path.join(full_path, plural_name_snake, "tools", "pdf")

        content = r'''import pymupdf

from __PLURAL_NAME_SNAKE__.tools.tool import Tool
from __PLURAL_NAME_SNAKE__.helpers.helper_pdf import HelperPdf


class MergePdf(Tool):

    NAME = 'merge_pdf'

    DESCRIPTION = (
        'Une dos o más documentos PDF en el orden de paths. output_path crea un PDF nuevo; los '
        'originales se conservan. No sobrescribe archivos.'
    )

    def invoke(self, paths: list[str], output_path: str) -> str:
        """Une archivos PDF en el orden indicado."""
        try:
            if not 2 <= len(paths) <= 50:
                raise ValueError("Indica entre 2 y 50 PDF.")
            output = HelperPdf.output_file(self.path(output_path))
            sources = [HelperPdf.input_file(self.path(path)) for path in paths]
            if sum(source.stat().st_size for source in sources) > HelperPdf.MAX_OUTPUT_BYTES:
                raise ValueError("Los PDF de entrada superan 200 MiB en total.")
            with pymupdf.open() as merged:
                for source in sources:
                    with HelperPdf.open_pdf(source) as document:
                        if merged.page_count + document.page_count > HelperPdf.MAX_PAGES:
                            raise ValueError("El PDF combinado supera 1000 páginas.")
                        merged.insert_pdf(document)
                HelperPdf.save_pdf(merged, output, garbage=3, deflate=True)
                total = merged.page_count
            return f"PDF combinado: {output}\nPáginas: {total}"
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
            file_name="merge_pdf.py",
            content=content,
        )
