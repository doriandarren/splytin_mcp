import os
from helpers.helper_file import HelperFile


class PythonLangchainReadZip:

    def invoke(self, full_path, plural_name_snake):
        """Genera el archivo read_zip.py."""

        folder_path = os.path.join(full_path, plural_name_snake, "tools", "zip")

        content = r'''from zipfile import ZipFile
from __PLURAL_NAME_SNAKE__.tools.tool import Tool
from __PLURAL_NAME_SNAKE__.tools.common.helper_document import HelperDocument


class ReadZip(Tool):

    NAME = 'read_zip'
    DESCRIPTION = 'Lista miembros de un ZIP, tamaños y paginación por índice desde 0.'

    def invoke(self, path: str, offset: int = 0, limit: int = 50) -> str:
        if offset < 0 or not 1 <= limit <= 200:
            raise ValueError("Paginación inválida.")
        with ZipFile(HelperDocument.input_file(self.path(path), ".zip")) as archive:
            items = archive.infolist()
            return HelperDocument.result({"total": len(items), "entries": [{"name": item.filename, "bytes": item.file_size, "compressed_bytes": item.compress_size} for item in items[offset:offset+limit]], "next_offset": offset+limit if offset+limit<len(items) else None})
'''

        content = content.replace(
            "__PLURAL_NAME_SNAKE__",
            plural_name_snake,
        )

        HelperFile.write(
            folder_path=folder_path,
            file_name="read_zip.py",
            content=content,
        )
