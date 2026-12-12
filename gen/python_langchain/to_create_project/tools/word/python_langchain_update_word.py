import os
from helpers.helper_file import HelperFile


class PythonLangchainUpdateWord:

    def invoke(self, full_path, plural_name_snake):
        """Genera el archivo update_word.py."""

        folder_path = os.path.join(full_path, plural_name_snake, "tools", "word")

        content = r'''from docx import Document
from __PLURAL_NAME_SNAKE__.tools.tool import Tool
from __PLURAL_NAME_SNAKE__.tools.common.helper_document import HelperDocument


class UpdateWord(Tool):

    NAME = 'update_word'
    DESCRIPTION = 'Añade párrafos a una copia de un DOCX; conserva el original.'

    def invoke(self, path: str, output_path: str, paragraphs: list[str]) -> str:
        doc = Document(HelperDocument.input_file(self.path(path), ".docx"))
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
            file_name="update_word.py",
            content=content,
        )
