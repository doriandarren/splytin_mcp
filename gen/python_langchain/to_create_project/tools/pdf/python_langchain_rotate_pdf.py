import os
from helpers.helper_file import HelperFile


class PythonLangchainRotatePdf:

    def invoke(self, full_path, plural_name_snake):
        """
        Genera el archivo rotate_pdf.py.
        """

        folder_path = os.path.join(full_path, plural_name_snake, "tools", "pdf")

        content = r'''from __PLURAL_NAME_SNAKE__.tools.tool import Tool
from __PLURAL_NAME_SNAKE__.helpers.helper_pdf import HelperPdf


class RotatePdf(Tool):

    NAME = 'rotate_pdf'

    DESCRIPTION = (
        'Gira páginas de un PDF en múltiplos de 90 grados (degrees: 90, 180, 270 o -90). pages '
        'omitido significa todas las páginas; numeración desde 1. Crea una copia nueva en '
        'output_path.'
    )

    def invoke(self, path: str, output_path: str, degrees: int = 90, pages: list[int] | None = None) -> str:
        """Rota las páginas indicadas respecto de su orientación actual."""
        try:
            if degrees not in {90, 180, 270, -90}:
                raise ValueError("degrees debe ser 90, 180, 270 o -90.")
            output = HelperPdf.output_file(self.path(output_path))
            with HelperPdf.open_pdf(self.path(path)) as document:
                indices = list(range(document.page_count)) if pages is None else HelperPdf.page_indices(pages, document.page_count)
                for index in indices:
                    page = document[index]
                    page.set_rotation((page.rotation + degrees) % 360)
                HelperPdf.save_pdf(document, output, garbage=3, deflate=True)
            return f"PDF girado: {output}\nPáginas modificadas: {len(indices)}"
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
            file_name="rotate_pdf.py",
            content=content,
        )
