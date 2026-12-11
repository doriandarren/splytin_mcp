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


class HelperAgentTools:

    @staticmethod
    def all() -> list[BaseTool]:
        """
        Devuelve todas las herramientas disponibles.
        """
        return [
            # Files
            ReadFile().as_langchain_tool(),
            ListFiles().as_langchain_tool(),
            WriteFile().as_langchain_tool(),
            SearchFile().as_langchain_tool(),
            Glob().as_langchain_tool(),
            
            # Console
            RunBash().as_langchain_tool(),
            
            # Images
            ReadImage().as_langchain_tool(),
            
            # Internet
            WebSearch().as_langchain_tool(),
            
            # PDF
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
            
        ]

    @staticmethod
    def readonly() -> list[BaseTool]:
        """
        Devuelve herramientas de solo lectura.
        """
        return [
            ReadFile().as_langchain_tool(),
            ListFiles().as_langchain_tool(),
            SearchFile().as_langchain_tool(),
            Glob().as_langchain_tool(),
            WebSearch().as_langchain_tool(),
            ReadImage().as_langchain_tool(),
            ReadPdf().as_langchain_tool(),
        ]

    @staticmethod
    def development() -> list[BaseTool]:
        """
        Devuelve herramientas para desarrollo.
        """
        return [
            ReadFile().as_langchain_tool(),
            ListFiles().as_langchain_tool(),
            WriteFile().as_langchain_tool(),
            SearchFile().as_langchain_tool(),
            Glob().as_langchain_tool(),
            RunBash().as_langchain_tool(),
            ReadImage().as_langchain_tool(),
            ReadPdf().as_langchain_tool(),
        ]
    
    @staticmethod
    def vision() -> list[BaseTool]:
        """
        Devuelve herramientas de análisis visual.
        """

        return [
            ReadImage().as_langchain_tool(),
        ]
'''

        # Crear el archivo
        HelperFile.write(
            folder_path=folder_path,
            file_name="helper_agent_tools.py",
            content=content
        )