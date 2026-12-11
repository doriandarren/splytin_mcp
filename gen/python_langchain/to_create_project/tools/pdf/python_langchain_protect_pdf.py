import os
from helpers.helper_file import HelperFile


class PythonLangchainProtectPdf:

    def invoke(self, full_path, plural_name_snake):
        """
        Genera el archivo protect_pdf.py.
        """

        folder_path = os.path.join(full_path, plural_name_snake, "tools", "pdf")

        content = r'''from pathlib import Path

import pymupdf
from langchain_core.tools import BaseTool, StructuredTool

from __PLURAL_NAME_SNAKE__.helpers.helper_pdf import HelperPdf

import getpass
import sys
import warnings
from __PLURAL_NAME_SNAKE__.helpers.helper_print import HelperPrint


class ProtectPdf:

    def invoke(self, path: str, output_path: str) -> str:
        """Protege un nuevo PDF mediante contraseña de apertura AES-256."""
        try:
            output = HelperPdf.output_file(output_path)
            with HelperPdf.open_pdf(path) as document:
                if not sys.stdin.isatty():
                    return "Protección no ejecutada: se requiere una terminal interactiva."
                if not HelperPrint.confirm(f"¿Crear una copia cifrada en {output}?"):
                    return "Protección cancelada por el usuario."
                # No pasar contraseñas al modelo ni al historial de herramientas.
                with warnings.catch_warnings():
                    warnings.simplefilter("error", getpass.GetPassWarning)
                    password = getpass.getpass("Contraseña del PDF (8-40 bytes UTF-8): ")
                    confirmation = getpass.getpass("Repite la contraseña: ")
                if password != confirmation:
                    return "Protección cancelada: las contraseñas no coinciden."
                if not 8 <= len(password.encode("utf-8")) <= 40:
                    raise ValueError("La contraseña debe tener entre 8 y 40 bytes UTF-8.")
                data = HelperPdf.document_bytes(
                    document,
                    garbage=3,
                    deflate=True,
                    encryption=pymupdf.PDF_ENCRYPT_AES_256,
                    owner_pw=password,
                    user_pw=password,
                )
                # Verificar que el resultado exige contraseña y permite abrirse.
                with pymupdf.open(stream=data, filetype="pdf") as check:
                    if not check.needs_pass or not check.authenticate(password) or check.page_count != document.page_count:
                        raise IOError("No se pudo verificar el cifrado.")
                HelperPdf.write_outputs([(output, data)])
            return f"PDF protegido con AES-256: {output}"
        except (KeyboardInterrupt, EOFError):
            return "Protección cancelada por el usuario."
        except Exception as error:
            # Evitar exponer datos del mecanismo de cifrado en los registros.
            return HelperPdf.report_error("protect_pdf", RuntimeError(f"Operación fallida ({type(error).__name__})."))

    def as_langchain_tool(self) -> BaseTool:
        return StructuredTool.from_function(
            func=self.invoke,
            name='protect_pdf',
            description='Crea una copia PDF cifrada AES-256 en output_path. Solicita la contraseña directamente al usuario por terminal sin mostrarla. No recibe contraseñas como argumentos. Requiere terminal interactiva, conserva el original y no sobrescribe.',
        )
'''

        content = content.replace(
            "__PLURAL_NAME_SNAKE__",
            plural_name_snake,
        )

        # Crear el archivo
        HelperFile.write(
            folder_path=folder_path,
            file_name="protect_pdf.py",
            content=content,
        )
