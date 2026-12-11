import os
from helpers.helper_file import HelperFile


class PythonLangchainGlob:

    def invoke(self, full_path, plural_name_snake):
        """
        Genera el archivo.
        """

        folder_path = os.path.join(full_path, plural_name_snake, "tools", "files")

        content = r'''import json
import glob

from pathlib import Path
from __PLURAL_NAME_SNAKE__.tools.tool import Tool


class Glob(Tool):

    NAME = "glob"

    DESCRIPTION = (
        "Busca rutas con patrones *, ? y []. "
        "** no es recursivo. "
        "Los nombres ocultos requieren un punto explícito. "
        "Las rutas relativas parten de la raíz del proyecto."
    )

    def invoke(self, pattern: str) -> str:
        """
        Busca archivos mediante un patrón.
        """

        pattern_path = self.path(pattern)

        paths = []

        for match in glob.glob(str(pattern_path)):

            resolved_path = Path(match).resolve()

            if resolved_path.is_relative_to(self.working_directory):

                paths.append(match)

        return json.dumps(
            {"paths": sorted(paths)},
            ensure_ascii=False
        )
'''

        content = content.replace("__PLURAL_NAME_SNAKE__", plural_name_snake)

        # Crear el archivo
        HelperFile.write(
            folder_path=folder_path,
            file_name="glob.py",
            content=content
        )