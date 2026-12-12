import os
from helpers.helper_file import HelperFile


class PythonLangchainAddExcelSheet:

    def invoke(self, full_path, plural_name_snake):
        """Genera el archivo add_excel_sheet.py."""

        folder_path = os.path.join(full_path, plural_name_snake, "tools", "excel")

        content = r'''from openpyxl import load_workbook
from __PLURAL_NAME_SNAKE__.tools.tool import Tool
from __PLURAL_NAME_SNAKE__.tools.common.helper_document import HelperDocument


class AddExcelSheet(Tool):

    NAME = 'add_excel_sheet'
    DESCRIPTION = 'Añade una hoja con filas a una copia XLSX.'

    def invoke(self, path: str, output_path: str, sheet_name: str, rows: list[list[str | int | float | bool | None]]) -> str:
        if len(rows) > 10000 or any(len(row) > 100 for row in rows):
            raise ValueError("Máximo 10000 filas y 100 columnas.")
        book = load_workbook(HelperDocument.input_file(self.path(path), ".xlsx"), keep_links=False)
        try:
            if sheet_name in book.sheetnames:
                raise ValueError("La hoja ya existe.")
            sheet = book.create_sheet(sheet_name)
            for r, row in enumerate(rows, 1):
                for c, value in enumerate(row, 1):
                    item = sheet.cell(r, c, value)
                    if isinstance(value, str):
                        item.data_type = "s"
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
            file_name="add_excel_sheet.py",
            content=content,
        )
