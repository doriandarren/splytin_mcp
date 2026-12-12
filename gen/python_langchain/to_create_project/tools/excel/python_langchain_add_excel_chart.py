import os
from helpers.helper_file import HelperFile


class PythonLangchainAddExcelChart:

    def invoke(self, full_path, plural_name_snake):
        """Genera el archivo add_excel_chart.py."""

        folder_path = os.path.join(full_path, plural_name_snake, "tools", "excel")

        content = r'''from openpyxl import load_workbook
from openpyxl.chart import BarChart, Reference
from openpyxl.utils.cell import coordinate_to_tuple
from __PLURAL_NAME_SNAKE__.tools.tool import Tool
from __PLURAL_NAME_SNAKE__.tools.common.helper_document import HelperDocument


class AddExcelChart(Tool):

    NAME = 'add_excel_chart'
    DESCRIPTION = 'Añade gráfico de barras a copia XLSX usando columna de categorías y columna de valores; primera fila del intervalo es cabecera.'

    def invoke(self, path: str, output_path: str, sheet_name: str, category_col: int, value_col: int, start_row: int, end_row: int, title: str = "Gráfico", anchor: str = "E2") -> str:
        if not 1 <= start_row < end_row <= 1048576 or end_row - start_row > 500 or not 1 <= category_col <= 16384 or not 1 <= value_col <= 16384:
            raise ValueError("Intervalo inválido; máximo 500 datos.")
        row, col = coordinate_to_tuple(anchor.upper())
        if not 1 <= row <= 1048576 or not 1 <= col <= 16384:
            raise ValueError("Ancla inválida.")
        book = load_workbook(HelperDocument.input_file(self.path(path), ".xlsx"), keep_links=False)
        try:
            sheet = book[sheet_name]
            chart = BarChart()
            chart.title = title
            chart.add_data(Reference(sheet, min_col=value_col, min_row=start_row, max_row=end_row), titles_from_data=True)
            chart.set_categories(Reference(sheet, min_col=category_col, min_row=start_row+1, max_row=end_row))
            sheet.add_chart(chart, anchor.upper())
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
            file_name="add_excel_chart.py",
            content=content,
        )
