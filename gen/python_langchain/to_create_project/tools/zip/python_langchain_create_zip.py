import os
from helpers.helper_file import HelperFile


class PythonLangchainCreateZip:

    def invoke(self, full_path, plural_name_snake):
        """Genera el archivo create_zip.py."""

        folder_path = os.path.join(full_path, plural_name_snake, "tools", "zip")

        content = r'''from io import BytesIO
from zipfile import ZipFile, ZIP_DEFLATED
from __PLURAL_NAME_SNAKE__.tools.tool import Tool
from __PLURAL_NAME_SNAKE__.tools.common.helper_document import HelperDocument


class CreateZip(Tool):

    NAME = 'create_zip'
    DESCRIPTION = 'Comprime una lista explícita de archivos del proyecto en un ZIP nuevo; no admite directorios ni enlaces fuera del proyecto.'

    def invoke(self, output_path: str, paths: list[str]) -> str:
        if not paths or len(paths) > HelperDocument.MAX_MEMBERS:
            raise ValueError("Lista de archivos inválida.")
        files = [self.path(path) for path in paths]
        if any(not file.is_file() for file in files) or len(set(files)) != len(files):
            raise ValueError("Archivos inexistentes o duplicados.")
        if sum(file.stat().st_size for file in files) > HelperDocument.MAX_EXPANDED_BYTES:
            raise ValueError("Tamaño total superior a 100 MiB.")
        buffer = BytesIO()
        with ZipFile(buffer, "w", compression=ZIP_DEFLATED) as archive:
            for file in files:
                archive.write(file, file.relative_to(self.working_directory).as_posix())
        return HelperDocument.save_bytes(self.path(output_path), buffer.getvalue(), ".zip")
'''

        content = content.replace(
            "__PLURAL_NAME_SNAKE__",
            plural_name_snake,
        )

        HelperFile.write(
            folder_path=folder_path,
            file_name="create_zip.py",
            content=content,
        )
