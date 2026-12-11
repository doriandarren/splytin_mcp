import os
from helpers.helper_file import HelperFile


class PythonLangchainGlob:

    def invoke(self, full_path, plural_name_snake):
        """
        Genera el archivo.
        """

        folder_path = os.path.join(full_path, plural_name_snake, "tools", "files")

        content = r'''
import json
import glob
from __PLURAL_NAME_SNAKE__.tools.tool import Tool, definition


class Glob(Tool):
    def definition(self) -> dict:
        return definition('glob', 'Busca rutas con patrones *, ? y []. ** no es recursivo; los nombres ocultos requieren un punto explícito.', {'pattern': 'Patrón relativo a la raíz o absoluto, por ejemplo tools/*.py.'})

    def use(self, arguments: dict | None = None) -> str:
        arguments = self.validate(arguments)
        paths = sorted(glob.glob(str(self.path(arguments["pattern"]))))
        return json.dumps({"paths": paths}, ensure_ascii=False)
'''

        content = content.replace("__PLURAL_NAME_SNAKE__", plural_name_snake)

        # Crear el archivo
        HelperFile.write(
            folder_path=folder_path,
            file_name="glob.py",
            content=content
        )