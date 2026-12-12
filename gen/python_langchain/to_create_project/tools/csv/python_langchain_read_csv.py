import os
from helpers.helper_file import HelperFile


class PythonLangchainReadCsv:

    def invoke(self, full_path, plural_name_snake):
        """Genera el archivo read_csv.py."""

        folder_path = os.path.join(full_path, plural_name_snake, "tools", "csv")

        content = r'''import csv
from itertools import islice
from __PLURAL_NAME_SNAKE__.tools.tool import Tool
from __PLURAL_NAME_SNAKE__.tools.common.helper_document import HelperDocument


class ReadCsv(Tool):

    NAME = 'read_csv'
    DESCRIPTION = 'Lee CSV por intervalo de filas (desde 1, incluyendo cabecera); devuelve filas y next_row. Separador configurable.'

    def invoke(self, path: str, start_row: int = 1, max_rows: int = 50, delimiter: str = ",") -> str:
        if delimiter not in {",", ";", "\t"} or start_row < 1 or not 1 <= max_rows <= 500:
            raise ValueError("Parámetros inválidos.")
        source = HelperDocument.input_file(self.path(path), ".csv")
        with source.open(encoding="utf-8-sig", newline="") as stream:
            reader = csv.reader(stream, delimiter=delimiter)
            rows = list(islice(reader, start_row-1, start_row-1+max_rows+1))
        return HelperDocument.result({"start_row": start_row, "rows": rows[:max_rows], "next_row": start_row+max_rows if len(rows)>max_rows else None})
'''

        content = content.replace(
            "__PLURAL_NAME_SNAKE__",
            plural_name_snake,
        )

        HelperFile.write(
            folder_path=folder_path,
            file_name="read_csv.py",
            content=content,
        )
