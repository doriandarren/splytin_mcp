import os
from helpers.helper_file import HelperFile


class PythonLangchainCreateWord:

    def invoke(self, full_path, plural_name_snake):
        """Genera el archivo create_word.py."""

        folder_path = os.path.join(full_path, plural_name_snake, "tools", "word")

        content = r'''from docx import Document
from __PLURAL_NAME_SNAKE__.tools.tool import Tool
from __PLURAL_NAME_SNAKE__.tools.common.helper_document import HelperDocument


class CreateWord(Tool):

    NAME = 'create_word'
    DESCRIPTION = 'Crea DOCX nuevo con título y párrafos de texto; no sobrescribe.'

    def invoke(self, output_path: str, title: str, paragraphs: list[str]) -> str:
        doc = Document()
        if title:
            doc.add_heading(title, 0)
        for paragraph in paragraphs:
            doc.add_paragraph(paragraph)
        return HelperDocument.save_office(doc, self.path(output_path), ".docx")
'''

        content = content.replace(
            "__PLURAL_NAME_SNAKE__",
            plural_name_snake,
        )

        HelperFile.write(
            folder_path=folder_path,
            file_name="create_word.py",
            content=content,
        )
