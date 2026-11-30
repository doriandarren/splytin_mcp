import os
from helpers.helper_file import HelperFile


class PythonLangchainHelperAgentTools:

    def invoke(self, full_path, plural_name_snake):
        self.create_init(full_path, plural_name_snake)
        self.create_helper_agent_tools(full_path, plural_name_snake)
        
    
    
    def create_init(self, full_path, plural_name_snake):
        """
        Genera el archivo.
        """

        folder_path = os.path.join(full_path, plural_name_snake, "helpers")

        content = r''''''

        # Crear el archivo
        HelperFile.write(
            folder_path=folder_path,
            file_name="__init__.py",
            content=content
        )
    
    
    
    def create_helper_agent_tools(self, full_path, plural_name_snake):
        """
        Genera el archivo.
        """

        folder_path = os.path.join(full_path, plural_name_snake, "helpers")

        content = f'''from langchain_core.tools import BaseTool

from {plural_name_snake}.tools.glob import Glob
from {plural_name_snake}.tools.list_files import ListFiles
from {plural_name_snake}.tools.read_file import ReadFile
from {plural_name_snake}.tools.run_bash import RunBash
from {plural_name_snake}.tools.search_file import SearchFile
from {plural_name_snake}.tools.web_search import WebSearch
from {plural_name_snake}.tools.write_file import WriteFile


class HelperAgentTools:

    @staticmethod
    def all() -> list[BaseTool]:
        """
        Devuelve todas las herramientas disponibles.
        """
        return [
            ReadFile().as_langchain_tool(),
            ListFiles().as_langchain_tool(),
            WriteFile().as_langchain_tool(),
            SearchFile().as_langchain_tool(),
            Glob().as_langchain_tool(),
            RunBash().as_langchain_tool(),
            WebSearch().as_langchain_tool(),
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
        ]

'''

        # Crear el archivo
        HelperFile.write(
            folder_path=folder_path,
            file_name="helper_agent_tools.py",
            content=content
        )