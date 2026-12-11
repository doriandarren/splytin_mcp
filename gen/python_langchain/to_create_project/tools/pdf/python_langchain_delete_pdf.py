import os
from helpers.helper_file import HelperFile


class PythonLangchainDeletePdf:

    def invoke(self, full_path, plural_name_snake):
        """
        Genera el archivo delete_pdf.py.
        """

        folder_path = os.path.join(full_path, plural_name_snake, "tools", "pdf")

        content = r'''from pathlib import Path

import pymupdf
from langchain_core.tools import BaseTool, StructuredTool

from __PLURAL_NAME_SNAKE__.helpers.helper_pdf import HelperPdf

import sys
from __PLURAL_NAME_SNAKE__.helpers.helper_print import HelperPrint


class DeletePdf:

    def invoke(self, path: str) -> str:
        """Elimina un PDF tras confirmación explícita desde la terminal."""
        try:
            raw_path = Path(path).expanduser()
            if raw_path.is_symlink():
                raise ValueError("No se eliminan enlaces simbólicos.")
            source = HelperPdf.input_file(path)
            with HelperPdf.open_pdf(source):
                pass
            if not sys.stdin.isatty():
                return "Eliminación no ejecutada: se requiere una terminal interactiva."
            before = source.stat()
            if not HelperPrint.confirm(f"¿Eliminar permanentemente {source}?"):
                return "Eliminación cancelada por el usuario."
            after = source.stat()
            if (before.st_dev, before.st_ino, before.st_size, before.st_mtime_ns) != (after.st_dev, after.st_ino, after.st_size, after.st_mtime_ns):
                raise RuntimeError("El archivo cambió durante la confirmación.")
            source.unlink()
            if source.exists():
                raise IOError("No se pudo verificar la eliminación.")
            return f"PDF eliminado: {source}"
        except Exception as error:
            return HelperPdf.report_error("delete_pdf", error)

    def as_langchain_tool(self) -> BaseTool:
        return StructuredTool.from_function(
            func=self.invoke,
            name='delete_pdf',
            description='Elimina permanentemente un PDF dentro del proyecto, únicamente tras confirmación humana interactiva. No es posible aprobar la eliminación desde argumentos del modelo. No disponible en procesos sin terminal. Utilizar solo si el usuario pide eliminar ese archivo.',
        )
'''

        content = content.replace(
            "__PLURAL_NAME_SNAKE__",
            plural_name_snake,
        )

        # Crear el archivo
        HelperFile.write(
            folder_path=folder_path,
            file_name="delete_pdf.py",
            content=content,
        )
