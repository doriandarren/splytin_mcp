import os
from helpers.helper_file import HelperFile


class PythonLangchainUpdateExcel:

    def invoke(self, full_path, plural_name_snake):
        """Genera el archivo update_excel.py."""

        folder_path = os.path.join(full_path, plural_name_snake, "tools", "excel")

        content = r'''from openpyxl import load_workbook
from openpyxl.utils.cell import coordinate_to_tuple
from __PLURAL_NAME_SNAKE__.tools.tool import Tool
from __PLURAL_NAME_SNAKE__.tools.common.helper_document import HelperDocument


class UpdateExcel(Tool):

    NAME = 'update_excel'
    DESCRIPTION = 'Actualiza una celda en una copia XLSX. Guarda cadenas literalmente; usa set_excel_formula para fórmulas.'

    def invoke(self, path: str, output_path: str, sheet_name: str, cell: str, value: str | int | float | bool | None) -> str:
        row, col = coordinate_to_tuple(cell.upper())
        if not 1 <= row <= 1048576 or not 1 <= col <= 16384:
            raise ValueError("Celda fuera del rango XLSX.")
        book = load_workbook(HelperDocument.input_file(self.path(path), ".xlsx"), keep_links=False)
        try:
            item = book[sheet_name].cell(row, col)
            item.value = value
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
            file_name="update_excel.py",
            content=content,
        )
