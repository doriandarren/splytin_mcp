import os
from helpers.helper_file import HelperFile


class PythonLangchainWriteFile:

    def invoke(self, full_path, plural_name_snake):
        """
        Genera el archivo.
        """

        folder_path = os.path.join(full_path, plural_name_snake, "tools", "files")

        content = r'''import json

from __PLURAL_NAME_SNAKE__.tools.tool import Tool


class WriteFile(Tool):

    NAME = "write_file"

    DESCRIPTION = (
        "Crea o sobrescribe un archivo UTF-8 y crea "
        "los directorios padre necesarios. "
        "Utiliza rutas dentro del proyecto activo y el formato "
        "de rutas del sistema operativo cliente. "
        "Acepta texto, objetos JSON y listas como contenido."
    )

    def invoke(
        self,
        path: str,
        content: str | dict | list,
    ) -> str:
        """
        Crea o actualiza un archivo.
        """

        try:

            # Convertir objetos y listas a JSON
            if isinstance(content, (dict, list)):

                content = json.dumps(
                    content,
                    ensure_ascii=False,
                    indent=2,
                )

            # Obtener ruta
            file_path = self.path(path)

            # Comprobar que no sea un directorio
            if file_path.is_dir():

                raise ValueError(
                    f"La ruta corresponde a un directorio: {file_path}"
                )

            # Comprobar el contenido
            if not isinstance(content, str):

                raise ValueError(
                    "El contenido debe ser una cadena de texto."
                )

            # Comprobar si el archivo existe
            existed = file_path.exists()

            # Crear directorios padre
            file_path.parent.mkdir(
                parents=True,
                exist_ok=True,
            )

            # Escribir archivo
            written = file_path.write_bytes(
                content.encode("utf-8")
            )

            # Devolver resultado
            return json.dumps(
                {
                    "success": True,
                    "path": str(file_path),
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