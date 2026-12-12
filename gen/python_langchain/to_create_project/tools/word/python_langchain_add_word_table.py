import os
from helpers.helper_file import HelperFile


class PythonLangchainAddWordTable:

    def invoke(self, full_path, plural_name_snake):
        """Genera el archivo add_word_table.py."""

        folder_path = os.path.join(full_path, plural_name_snake, "tools", "word")

        content = r'''from docx import Document
from __PLURAL_NAME_SNAKE__.tools.tool import Tool
from __PLURAL_NAME_SNAKE__.tools.common.helper_document import HelperDocument


class AddWordTable(Tool):

    NAME = 'add_word_table'
    DESCRIPTION = 'Añade una tabla rectangular con cabeceras a una copia DOCX.'

    def invoke(self, path: str, output_path: str, headers: list[str], rows: list[list[str]]) -> str:
        if not headers or len(headers) > 50 or len(rows) > 1000 or any(len(row) != len(headers) for row in rows):
            raise ValueError("Tabla inválida: máximo 50 columnas y 1000 filas.")
        doc = Document(HelperDocument.input_file(self.path(path), ".docx"))
        table = doc.add_table(rows=1, cols=len(headers))
        table.style = "Table Grid"
        for cell, value in zip(table.rows[0].cells, headers):
            cell.text = value
        for row in rows:
            for cell, value in zip(table.add_row().cells, row):
                cell.text = value
        return HelperDocument.save_office(doc, self.path(output_path), ".docx")
'''

        content = content.replace(
            "__PLURAL_NAME_SNAKE__",
            plural_name_snake,
        )

        HelperFile.write(
            folder_path=folder_path,
            file_name="add_word_table.py",
            content=content,
        )
