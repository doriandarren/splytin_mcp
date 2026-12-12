import os
from helpers.helper_file import HelperFile


class PythonLangchainAnalyzeCsv:

    def invoke(self, full_path, plural_name_snake):
        """Genera el archivo analyze_csv.py."""

        folder_path = os.path.join(full_path, plural_name_snake, "tools", "csv")

        content = r'''import csv
import math
from __PLURAL_NAME_SNAKE__.tools.tool import Tool
from __PLURAL_NAME_SNAKE__.tools.common.helper_document import HelperDocument


class AnalyzeCsv(Tool):

    NAME = 'analyze_csv'
    DESCRIPTION = 'Calcula cantidad, suma, mínimo, máximo y media de valores numéricos de una columna CSV; ignora celdas no numéricas o no finitas.'

    def invoke(self, path: str, column: str, delimiter: str = ",") -> str:
        if delimiter not in {",", ";", "\t"}:
            raise ValueError("Separador inválido.")
        source = HelperDocument.input_file(self.path(path), ".csv")
        count = skipped = 0
        total = 0.0
        minimum = maximum = None
        with source.open(encoding="utf-8-sig", newline="") as stream:
            reader = csv.DictReader(stream, delimiter=delimiter)
            if not reader.fieldnames or reader.fieldnames.count(column) != 1:
                raise ValueError("Columna inexistente o ambigua.")
            for row in reader:
                try:
                    number = float(row[column] or "")
                    if not math.isfinite(number):
                        raise ValueError()
                except (ValueError, TypeError):
                    skipped += 1
                    continue
                total += number
                if not math.isfinite(total):
                    raise ValueError("Desbordamiento numérico.")
                count += 1
                minimum = number if minimum is None else min(minimum, number)
                maximum = number if maximum is None else max(maximum, number)
        return HelperDocument.result({"column": column, "count": count, "skipped": skipped, "sum": total, "min": minimum, "max": maximum, "mean": total/count if count else None})
'''

        content = content.replace(
            "__PLURAL_NAME_SNAKE__",
            plural_name_snake,
        )

        HelperFile.write(
            folder_path=folder_path,
            file_name="analyze_csv.py",
            content=content,
        )
