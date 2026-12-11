import os
from helpers.helper_file import HelperFile


class PythonLangchainReadFile:

    def invoke(self, full_path, plural_name_snake):
        """
        Genera el archivo.
        """

        folder_path = os.path.join(full_path, plural_name_snake, "tools", "files")

        content = r'''from __PLURAL_NAME_SNAKE__.tools.tool import Tool


class ReadFile(Tool):

    NAME = "read_file"

    DESCRIPTION = (
        "Lee un archivo de texto UTF-8. "
        "Las rutas relativas parten de la raíz del proyecto."
    )

    def invoke(self, path: str) -> str:
        """
        Lee el contenido de un archivo.
        """

        return self.path(path).read_text(encoding="utf-8")
        
        
'''

        content = content.replace("__PLURAL_NAME_SNAKE__", plural_name_snake)
        
        
        # Crear el archivo
        HelperFile.write(
            folder_path=folder_path,
            file_name="read_file.py",
            content=content
        )