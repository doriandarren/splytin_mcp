import os
from helpers.helper_file import HelperFile


class PythonLangchainListFiles:

    def invoke(self, full_path, plural_name_snake):
        """
        Genera el archivo.
        """

        folder_path = os.path.join(full_path, plural_name_snake, "tools", "files")

        content = r'''import json

from __PLURAL_NAME_SNAKE__.tools.tool import Tool


class ListFiles(Tool):

    NAME = "list_files"

    DESCRIPTION = (
        "Lista los hijos inmediatos de un directorio, "
        "incluidos los ocultos; no es recursivo. "
        "Usa . para la raíz del proyecto."
    )

    def invoke(self, path: str = ".") -> str:

        directory = self.path(path)

        entries = [
            {
                "name": item.name,
                "type": (
                    "link" if item.is_symlink()
                    else "directory" if item.is_dir()
                    else "file"
                ),
            }
            for item in sorted(directory.iterdir(), key=lambda item: item.name)
        ]

        return json.dumps(
            {"path": str(directory), "entries": entries},
            ensure_ascii=False
        )
'''

        content = content.replace("__PLURAL_NAME_SNAKE__", plural_name_snake)

        # Crear el archivo
        HelperFile.write(
            folder_path=folder_path,
            file_name="list_files.py",
            content=content
        )