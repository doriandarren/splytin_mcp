import os
from helpers.helper_file import HelperFile


class PythonLangchainListFiles:

    def invoke(self, full_path, plural_name_snake):
        """
        Genera el archivo.
        """

        folder_path = os.path.join(full_path, plural_name_snake, "tools", "files")

        content = r'''import json

from __PLURAL_NAME_SNAKE__.tools.tool import Tool, definition


class ListFiles(Tool):
    def definition(self) -> dict:
        return definition('list_files', 'Lista los hijos inmediatos de un directorio, incluidos los ocultos; no es recursivo.', {'path': 'Directorio; usa . para la raíz del proyecto.'})

    def use(self, arguments: dict | None = None) -> str:
        arguments = self.validate(arguments)
        path = self.path(arguments["path"])
        entries = [
            {"name": item.name, "type": "link" if item.is_symlink() else "directory" if item.is_dir() else "file"}
            for item in sorted(path.iterdir(), key=lambda item: item.name)
        ]
        return json.dumps({"path": str(path), "entries": entries}, ensure_ascii=False)
'''

        content = content.replace("__PLURAL_NAME_SNAKE__", plural_name_snake)

        # Crear el archivo
        HelperFile.write(
            folder_path=folder_path,
            file_name="list_files.py",
            content=content
        )