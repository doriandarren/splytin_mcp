import os
from helpers.helper_file import HelperFile


class PythonLangchainReadWord:

    def invoke(self, full_path, plural_name_snake):
        """Genera el archivo read_word.py."""

        folder_path = os.path.join(full_path, plural_name_snake, "tools", "word")

        content = r'''from docx import Document
from __PLURAL_NAME_SNAKE__.tools.tool import Tool
from __PLURAL_NAME_SNAKE__.tools.common.helper_document import HelperDocument


class ReadWord(Tool):

    NAME = 'read_word'
    DESCRIPTION = 'Lee párrafos y tablas DOCX en texto, por offset; no interpreta imágenes ni encabezados.'

    def invoke(self, path: str, offset: int = 0, limit: int = 6000) -> str:
        doc = Document(HelperDocument.input_file(self.path(path), ".docx"))
        parts = [p.text for p in doc.paragraphs]
        for i, table in enumerate(doc.tables, 1):
            parts.append(f"[Tabla {i}]")
            parts.extend(" | ".join(cell.text for cell in row.cells) for row in table.rows)
        return HelperDocument.text_chunk("\n".join(parts), offset, limit)
'''

        content = content.replace(
            "__PLURAL_NAME_SNAKE__",
            plural_name_snake,
        )

        HelperFile.write(
            folder_path=folder_path,
            file_name="read_word.py",
            content=content,
        )
