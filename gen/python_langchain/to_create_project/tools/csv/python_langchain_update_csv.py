import os
from helpers.helper_file import HelperFile


class PythonLangchainUpdateCsv:

    def invoke(self, full_path, plural_name_snake):
        """Genera el archivo update_csv.py."""

        folder_path = os.path.join(full_path, plural_name_snake, "tools", "csv")

        content = r'''import csv
from io import StringIO
from __PLURAL_NAME_SNAKE__.tools.tool import Tool
from __PLURAL_NAME_SNAKE__.tools.common.helper_document import HelperDocument


class UpdateCsv(Tool):

    NAME = 'update_csv'
    DESCRIPTION = 'Añade filas a una copia CSV; valida ancho respecto a la cabecera.'

    def invoke(self, path: str, output_path: str, rows: list[list[str]], delimiter: str = ",") -> str:
        if delimiter not in {",", ";", "\t"}:
            raise ValueError("Separador inválido.")
        source = HelperDocument.input_file(self.path(path), ".csv")
        with source.open(encoding="utf-8-sig", newline="") as stream:
            existing = list(csv.reader(stream, delimiter=delimiter))
        if not existing or any(len(row) != len(existing[0]) for row in rows):
            raise ValueError("CSV vacío o filas incompatibles con la cabecera.")
        buffer = StringIO(newline="")
        writer = csv.writer(buffer, delimiter=delimiter)
        writer.writerows(existing)
        writer.writerows(rows)
        return HelperDocument.save_bytes(self.path(output_path), buffer.getvalue().encode("utf-8"), ".csv")
'''

        content = content.replace(
            "__PLURAL_NAME_SNAKE__",
            plural_name_snake,
        )

        HelperFile.write(
            folder_path=folder_path,
            file_name="update_csv.py",
            content=content,
        )
