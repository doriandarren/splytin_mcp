import os
from helpers.helper_file import HelperFile


class PythonLangchainReadExcel:

    def invoke(self, full_path, plural_name_snake):
        """Genera el archivo read_excel.py."""

        folder_path = os.path.join(full_path, plural_name_snake, "tools", "excel")

        content = r'''from openpyxl import load_workbook
from __PLURAL_NAME_SNAKE__.tools.tool import Tool
from __PLURAL_NAME_SNAKE__.tools.common.helper_document import HelperDocument


class ReadExcel(Tool):

    NAME = 'read_excel'
    DESCRIPTION = 'Lee un intervalo de XLSX (filas y columnas desde 1), devuelve fórmulas por defecto; no calcula fórmulas.'

    def invoke(self, path: str, sheet_name: str = "", start_row: int = 1, end_row: int = 20, start_col: int = 1, end_col: int = 10, data_only: bool = False) -> str:
        if not 1 <= start_row <= end_row <= 1048576 or not 1 <= start_col <= end_col <= 16384 or (end_row-start_row+1)*(end_col-start_col+1) > 500:
            raise ValueError("Intervalo inválido o superior a 500 celdas.")
        book = load_workbook(HelperDocument.input_file(self.path(path), ".xlsx"), read_only=True, data_only=data_only, keep_links=False)
        try:
            sheet = book[sheet_name] if sheet_name else book.active
            if sheet is None:
                raise ValueError("No hay hoja activa.")
            rows = list(sheet.iter_rows(min_row=start_row, max_row=end_row, min_col=start_col, max_col=end_col, values_only=True))
            return HelperDocument.result({"sheet": sheet.title, "sheets": book.sheetnames, "start_row": start_row, "start_col": start_col, "rows": rows})
        finally:
            book.close()
'''

        content = content.replace(
            "__PLURAL_NAME_SNAKE__",
            plural_name_snake,
        )

        HelperFile.write(
            folder_path=folder_path,
            file_name="read_excel.py",
            content=content,
        )
