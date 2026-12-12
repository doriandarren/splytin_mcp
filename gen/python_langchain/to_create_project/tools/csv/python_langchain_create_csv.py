import os
from helpers.helper_file import HelperFile


class PythonLangchainCreateCsv:

    def invoke(self, full_path, plural_name_snake):
        """Genera el archivo create_csv.py."""

        folder_path = os.path.join(full_path, plural_name_snake, "tools", "csv")

        content = r'''import csv
from io import StringIO
from __PLURAL_NAME_SNAKE__.tools.tool import Tool
from __PLURAL_NAME_SNAKE__.tools.common.helper_document import HelperDocument


class CreateCsv(Tool):

    NAME = 'create_csv'
    DESCRIPTION = 'Crea CSV UTF-8 nuevo con cabeceras y filas rectangulares. delimiter puede ser coma, punto y coma o tabulador.'

    def invoke(self, output_path: str, headers: list[str], rows: list[list[str]], delimiter: str = ",") -> str:
        if delimiter not in {",", ";", "\t"} or not headers or any(len(row) != len(headers) for row in rows):
            raise ValueError("Separador o dimensiones inválidos.")
        buffer = StringIO(newline="")
        writer = csv.writer(buffer, delimiter=delimiter)
        writer.writerow(headers)
        writer.writerows(rows)
        return HelperDocument.save_bytes(self.path(output_path), buffer.getvalue().encode("utf-8"), ".csv")
'''

        content = content.replace(
            "__PLURAL_NAME_SNAKE__",
            plural_name_snake,
        )

        HelperFile.write(
            folder_path=folder_path,
            file_name="create_csv.py",
            content=content,
        )
