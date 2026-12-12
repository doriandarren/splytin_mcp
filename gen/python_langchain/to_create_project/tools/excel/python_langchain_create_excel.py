import os
from helpers.helper_file import HelperFile


class PythonLangchainCreateExcel:

    def invoke(self, full_path, plural_name_snake):
        """Genera el archivo create_excel.py."""

        folder_path = os.path.join(full_path, plural_name_snake, "tools", "excel")

        content = r'''from openpyxl import Workbook
from __PLURAL_NAME_SNAKE__.tools.tool import Tool
from __PLURAL_NAME_SNAKE__.tools.common.helper_document import HelperDocument


class CreateExcel(Tool):

    NAME = 'create_excel'
    DESCRIPTION = 'Crea XLSX nuevo con una hoja y filas; cadenas que comienzan por = se guardan como texto, usa set_excel_formula para fórmulas.'

    def invoke(self, output_path: str, rows: list[list[str | int | float | bool | None]], sheet_name: str = "Sheet1") -> str:
        if len(rows) > 10000 or any(len(row) > 100 for row in rows):
            raise ValueError("Máximo 10000 filas y 100 columnas.")
        book = Workbook()
        sheet = book.active
        if sheet is None:
            raise RuntimeError("No hay hoja activa.")
        sheet.title = sheet_name
        for r, row in enumerate(rows, 1):
            for c, value in enumerate(row, 1):
                item = sheet.cell(r, c, value)
                if isinstance(value, str):
                    item.data_type = "s"
        return HelperDocument.save_office(book, self.path(output_path), ".xlsx")
'''

        content = content.replace(
            "__PLURAL_NAME_SNAKE__",
            plural_name_snake,
        )

        HelperFile.write(
            folder_path=folder_path,
            file_name="create_excel.py",
            content=content,
        )
