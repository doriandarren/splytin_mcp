import os
from helpers.helper_file import HelperFile


class PythonLangchainSearchFile:

    def invoke(self, full_path, plural_name_snake):
        """
        Genera el archivo.
        """

        folder_path = os.path.join(full_path, plural_name_snake, "tools", "files")

        content = r'''import json
import os
from pathlib import Path
from __PLURAL_NAME_SNAKE__.tools.tool import Tool, definition


class SearchFile(Tool):
    def definition(self) -> dict:
        return definition('search_file', 'Busca texto literal distinguiendo mayúsculas en un archivo o directorio recursivamente. Omite enlaces simbólicos y archivos binarios; devuelve hasta 200 coincidencias.', {'path': 'Archivo o directorio.', 'query': 'Texto literal de una sola línea.'})

    def use(self, arguments: dict | None = None) -> str:
        arguments = self.validate(arguments)
        path = self.path(arguments["path"])
        query = arguments["query"]
        if "\n" in query or "\r" in query:
            raise ValueError("query debe ocupar una sola línea")
        if not path.exists():
            raise FileNotFoundError(str(path))
        matches, skipped = [], []

        def onerror(error):
            skipped.append(str(error.filename))

        def files():
            if not path.is_dir():
                yield path
                return
            for directory, dirs, names in os.walk(path, onerror=onerror, followlinks=False):
                dirs[:] = sorted(name for name in dirs if not (Path(directory) / name).is_symlink())
                for name in sorted(names):
                    yield Path(directory) / name

        for file in files():
            if file.is_symlink() or not file.is_file():
                continue
            try:
                with file.open("rb") as stream:
                    if b"\0" in stream.read(8192):
                        skipped.append(str(file))
                        continue
                    stream.seek(0)
                    for number, raw in enumerate(stream, 1):
                        line = raw.decode("utf-8", errors="replace")
                        if query in line:
                            if len(matches) == 200:
                                return json.dumps({"matches": matches, "truncated": True, "skipped": skipped}, ensure_ascii=False)
                            matches.append({"path": str(file), "line": number, "text": line.rstrip("\r\n")})
            except OSError:
                skipped.append(str(file))
        return json.dumps({"matches": matches, "truncated": False, "skipped": skipped}, ensure_ascii=False)
'''

        content = content.replace("__PLURAL_NAME_SNAKE__", plural_name_snake)

        # Crear el archivo
        HelperFile.write(
            folder_path=folder_path,
            file_name="search_file.py",
            content=content
        )