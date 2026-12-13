import os
from helpers.helper_file import HelperFile


class PythonLangchainHelperAgentTools:    
    
    def invoke(self, full_path, plural_name_snake):
        """
        Genera el archivo.
        """

        folder_path = os.path.join(full_path, plural_name_snake, "helpers")

        content = f'''from langchain_core.tools import BaseTool

# Files
from {plural_name_snake}.tools.files.glob import Glob
from {plural_name_snake}.tools.files.list_files import ListFiles
from {plural_name_snake}.tools.files.read_file import ReadFile
from {plural_name_snake}.tools.files.search_file import SearchFile
from {plural_name_snake}.tools.files.write_file import WriteFile

# Console
from {plural_name_snake}.tools.console.run_bash import RunBash

# Internet
from {plural_name_snake}.tools.internet.web_search import WebSearch

# Images
from {plural_name_snake}.tools.images.read_image import ReadImage

# PDF
from {plural_name_snake}.tools.pdf.create_pdf import CreatePdf
from {plural_name_snake}.tools.pdf.read_pdf import ReadPdf
from {plural_name_snake}.tools.pdf.update_pdf import UpdatePdf
from {plural_name_snake}.tools.pdf.delete_pdf import DeletePdf
from {plural_name_snake}.tools.pdf.merge_pdf import MergePdf
from {plural_name_snake}.tools.pdf.split_pdf import SplitPdf
from {plural_name_snake}.tools.pdf.extract_pdf import ExtractPdf
from {plural_name_snake}.tools.pdf.rotate_pdf import RotatePdf
from {plural_name_snake}.tools.pdf.compress_pdf import CompressPdf
from {plural_name_snake}.tools.pdf.protect_pdf import ProtectPdf
from {plural_name_snake}.tools.pdf.pdf_to_image import PdfToImage
from {plural_name_snake}.tools.pdf.image_to_pdf import ImageToPdf
from {plural_name_snake}.tools.pdf.pdf_info import PdfInfo



# Word
from {plural_name_snake}.tools.word.create_word import CreateWord
from {plural_name_snake}.tools.word.read_word import ReadWord
from {plural_name_snake}.tools.word.update_word import UpdateWord
from {plural_name_snake}.tools.word.add_word_table import AddWordTable

# Excel
from {plural_name_snake}.tools.excel.create_excel import CreateExcel
from {plural_name_snake}.tools.excel.read_excel import ReadExcel
from {plural_name_snake}.tools.excel.update_excel import UpdateExcel
from {plural_name_snake}.tools.excel.add_excel_sheet import AddExcelSheet
from {plural_name_snake}.tools.excel.set_excel_formula import SetExcelFormula
from {plural_name_snake}.tools.excel.add_excel_chart import AddExcelChart

# PowerPoint
from {plural_name_snake}.tools.powerpoint.create_powerpoint import CreatePowerpoint
from {plural_name_snake}.tools.powerpoint.read_powerpoint import ReadPowerpoint
from {plural_name_snake}.tools.powerpoint.update_powerpoint import UpdatePowerpoint

# CSV
from {plural_name_snake}.tools.csv.create_csv import CreateCsv
from {plural_name_snake}.tools.csv.read_csv import ReadCsv
from {plural_name_snake}.tools.csv.update_csv import UpdateCsv
from {plural_name_snake}.tools.csv.analyze_csv import AnalyzeCsv

# ZIP
from {plural_name_snake}.tools.zip.create_zip import CreateZip
from {plural_name_snake}.tools.zip.read_zip import ReadZip
from {plural_name_snake}.tools.zip.extract_zip import ExtractZip

# JSON
from {plural_name_snake}.tools.json.create_json import CreateJson
from {plural_name_snake}.tools.json.read_json import ReadJson
from {plural_name_snake}.tools.json.update_json import UpdateJson

# XML
from {plural_name_snake}.tools.xml.create_xml import CreateXml
from {plural_name_snake}.tools.xml.read_xml import ReadXml
from {plural_name_snake}.tools.xml.update_xml import UpdateXml

# HTTP
from {plural_name_snake}.tools.http.http_get import HttpGet




class HelperAgentTools:

    @staticmethod
    def all() -> list[BaseTool]:
        """
        Devuelve todas las herramientas disponibles.
        """

        return [

            # ==================================================
            # FILES
            # ==================================================

            ReadFile().as_langchain_tool(),
            ListFiles().as_langchain_tool(),
            WriteFile().as_langchain_tool(),
            SearchFile().as_langchain_tool(),
            Glob().as_langchain_tool(),

            # ==================================================
            # CONSOLE
            # ==================================================

            RunBash().as_langchain_tool(),

            # ==================================================
            # INTERNET
            # ==================================================

            WebSearch().as_langchain_tool(),

            # ==================================================
            # IMAGES
            # ==================================================

            ReadImage().as_langchain_tool(),

            # ==================================================
            # PDF
            # ==================================================

            CreatePdf().as_langchain_tool(),
            ReadPdf().as_langchain_tool(),
            UpdatePdf().as_langchain_tool(),
            DeletePdf().as_langchain_tool(),
            MergePdf().as_langchain_tool(),
            SplitPdf().as_langchain_tool(),
            ExtractPdf().as_langchain_tool(),
            RotatePdf().as_langchain_tool(),
            CompressPdf().as_langchain_tool(),
            ProtectPdf().as_langchain_tool(),
            PdfToImage().as_langchain_tool(),
            ImageToPdf().as_langchain_tool(),
            PdfInfo().as_langchain_tool(),
            
            
            # ==================================================
            # WORD
            # ==================================================

            CreateWord().as_langchain_tool(),
            ReadWord().as_langchain_tool(),
            UpdateWord().as_langchain_tool(),
            AddWordTable().as_langchain_tool(),

            # ==================================================
            # EXCEL
            # ==================================================

            CreateExcel().as_langchain_tool(),
            ReadExcel().as_langchain_tool(),
            UpdateExcel().as_langchain_tool(),
            AddExcelSheet().as_langchain_tool(),
            SetExcelFormula().as_langchain_tool(),
            AddExcelChart().as_langchain_tool(),

            # ==================================================
            # POWERPOINT
            # ==================================================

            CreatePowerpoint().as_langchain_tool(),
            ReadPowerpoint().as_langchain_tool(),
            UpdatePowerpoint().as_langchain_tool(),

            # ==================================================
            # CSV
            # ==================================================

            CreateCsv().as_langchain_tool(),
            ReadCsv().as_langchain_tool(),
            UpdateCsv().as_langchain_tool(),
            AnalyzeCsv().as_langchain_tool(),

            # ==================================================
            # ZIP
            # ==================================================

            CreateZip().as_langchain_tool(),
            ReadZip().as_langchain_tool(),
            ExtractZip().as_langchain_tool(),

            # ==================================================
            # JSON
            # ==================================================

            CreateJson().as_langchain_tool(),
            ReadJson().as_langchain_tool(),
            UpdateJson().as_langchain_tool(),

            # ==================================================
            # XML
            # ==================================================

            CreateXml().as_langchain_tool(),
            ReadXml().as_langchain_tool(),
            UpdateXml().as_langchain_tool(),

            # ==================================================
            # HTTP
            # ==================================================

            HttpGet().as_langchain_tool(),

        ]
'''

        # Crear el archivo
        HelperFile.write(
            folder_path=folder_path,
            file_name="helper_agent_tools.py",
            content=content
        )