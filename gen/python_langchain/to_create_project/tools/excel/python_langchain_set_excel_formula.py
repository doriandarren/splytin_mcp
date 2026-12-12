import os
from helpers.helper_file import HelperFile


class PythonLangchainSetExcelFormula:

    def invoke(self, full_path, plural_name_snake):
        """Genera el archivo set_excel_formula.py."""

        folder_path = os.path.join(full_path, plural_name_snake, "tools", "excel")

        content = r'''import re
from openpyxl import load_workbook
from openpyxl.utils.cell import coordinate_to_tuple
from __PLURAL_NAME_SNAKE__.tools.tool import Tool
from __PLURAL_NAME_SNAKE__.tools.common.helper_document import HelperDocument


class SetExcelFormula(Tool):

    NAME = 'set_excel_formula'
    DESCRIPTION = 'Inserta una fórmula Excel en una copia XLSX; no evalúa el resultado. Solo fórmulas locales sencillas, sin enlaces externos.'

    def invoke(self, path: str, output_path: str, sheet_name: str, cell: str, formula: str) -> str:
        if not formula.startswith("=") or len(formula) > 1000 or not re.fullmatch(r"[A-Za-z0-9_.$:+*/^(),% =<>-]+", formula):
            raise ValueError("Fórmula no admitida; usa referencias locales y operaciones sencillas.")
        # Allowlist de funciones; sin DDE, web, vínculos ni funciones externas.
        functions = re.findall(r"([A-Za-z_][A-Za-z0-9_.]*)\s*\(", formula)
        if any(f.upper() not in {"SUM", "AVERAGE", "MIN", "MAX", "COUNT", "COUNTA", "IF", "ROUND", "ABS", "AND", "OR", "NOT"} for f in functions):
            raise ValueError("Función no admitida.")
        row, col = coordinate_to_tuple(cell.upper())
        if not 1 <= row <= 1048576 or not 1 <= col <= 16384:
            raise ValueError("Celda fuera de rango.")
        book = load_workbook(HelperDocument.input_file(self.path(path), ".xlsx"), keep_links=False)
        try:
            book[sheet_name].cell(row, col, formula)
            return HelperDocument.save_office(book, self.path(output_path), ".xlsx")
        finally:
            book.close()
'''

        content = content.replace(
            "__PLURAL_NAME_SNAKE__",
            plural_name_snake,
        )

        HelperFile.write(
            folder_path=folder_path,
            file_name="set_excel_formula.py",
            content=content,
        )
