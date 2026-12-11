import os
from helpers.helper_file import HelperFile


class PythonLangchainWriteFile:

    def invoke(self, full_path, plural_name_snake):
        """
        Genera el archivo.
        """

        folder_path = os.path.join(full_path, plural_name_snake, "tools", "files")

        content = r'''import json

from __PLURAL_NAME_SNAKE__.tools.tool import Tool, definition


class WriteFile(Tool):

    def definition(self) -> dict:
        return definition(
            "write_file",
            "Crea o sobrescribe un archivo UTF-8 y crea "
            "los directorios padre necesarios.",
            {
                "path": (
                    "Ruta absoluta del archivo dentro del proyecto activo. "
                    "Utiliza el formato de rutas del sistema operativo cliente. "
                    "No confundas la raíz del proyecto con la raíz del sistema."
                ),
                "content": (
                    "Contenido del archivo. "
                    "Acepta texto, objetos JSON y listas."
                ),
            }
        )

    def use(self, arguments: dict | None = None) -> str:

        try:
            # Convertir objetos y listas antes de validar
            if isinstance(arguments, dict):
                content = arguments.get("content")

                if isinstance(content, (dict, list)):
                    arguments = {
                        **arguments,
                        "content": json.dumps(
                            content,
                            ensure_ascii=False,
                            indent=2,
                        ),
                    }

            # Validar argumentos
            arguments = self.validate(arguments)

            # Obtener ruta y contenido
            path = self.path(arguments["path"])
            content = arguments["content"]

            # Comprobar que no sea un directorio
            if path.is_dir():
                raise ValueError(
                    f"La ruta corresponde a un directorio: {path}"
                )

            # Comprobar el contenido
            if not isinstance(content, str):
                raise ValueError(
                    "El contenido debe ser una cadena de texto."
                )

            # Comprobar si el archivo existe
            existed = path.exists()

            # Crear directorios padre
            path.parent.mkdir(parents=True, exist_ok=True)

            # Escribir archivo
            written = path.write_bytes(
                content.encode("utf-8")
            )

            # Devolver resultado
            return json.dumps(
                {
                    "success": True,
                    "path": str(path),
                    "action": "updated" if existed else "created",
                    "bytes_written": written,
                },
                ensure_ascii=False,
            )

        except Exception as error:
            return json.dumps(
                {
                    "success": False,
                    "error": str(error),
                },
                ensure_ascii=False,
            )
'''

        content = content.replace("__PLURAL_NAME_SNAKE__", plural_name_snake)

        # Crear el archivo
        HelperFile.write(
            folder_path=folder_path,
            file_name="write_file.py",
            content=content
        )