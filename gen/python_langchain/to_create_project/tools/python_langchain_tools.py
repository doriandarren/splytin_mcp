import os
from gen.python_langchain.to_create_project.tools.images.python_langchain_read_image import PythonLangchainReadImage
from gen.python_langchain.to_create_project.tools.files.python_langchain_glob import PythonLangchainGlob
from gen.python_langchain.to_create_project.tools.files.python_langchain_list_files import PythonLangchainListFiles
from gen.python_langchain.to_create_project.tools.files.python_langchain_read_file import PythonLangchainReadFile
from gen.python_langchain.to_create_project.tools.pdf.python_langchain_compress_pdf import PythonLangchainCompressPdf
from gen.python_langchain.to_create_project.tools.pdf.python_langchain_create_pdf import PythonLangchainCreatePdf
from gen.python_langchain.to_create_project.tools.pdf.python_langchain_delete_pdf import PythonLangchainDeletePdf
from gen.python_langchain.to_create_project.tools.pdf.python_langchain_extract_pdf import PythonLangchainExtractPdf
from gen.python_langchain.to_create_project.tools.pdf.python_langchain_helper_pdf import PythonLangchainHelperPdf
from gen.python_langchain.to_create_project.tools.pdf.python_langchain_image_to_pdf import PythonLangchainImageToPdf
from gen.python_langchain.to_create_project.tools.pdf.python_langchain_merge_pdf import PythonLangchainMergePdf
from gen.python_langchain.to_create_project.tools.pdf.python_langchain_pdf_info import PythonLangchainPdfInfo
from gen.python_langchain.to_create_project.tools.pdf.python_langchain_pdf_to_image import PythonLangchainPdfToImage
from gen.python_langchain.to_create_project.tools.pdf.python_langchain_protect_pdf import PythonLangchainProtectPdf
from gen.python_langchain.to_create_project.tools.pdf.python_langchain_read_pdf import PythonLangchainReadPdf
from gen.python_langchain.to_create_project.tools.console.python_langchain_run_bash import PythonLangchainRunBash
from gen.python_langchain.to_create_project.tools.files.python_langchain_search_file import PythonLangchainSearchFile
from gen.python_langchain.to_create_project.tools.internet.python_langchain_web_search import PythonLangchainWebSearch
from gen.python_langchain.to_create_project.tools.files.python_langchain_write_file import PythonLangchainWriteFile
from gen.python_langchain.to_create_project.tools.pdf.python_langchain_rotate_pdf import PythonLangchainRotatePdf
from gen.python_langchain.to_create_project.tools.pdf.python_langchain_split_pdf import PythonLangchainSplitPdf
from gen.python_langchain.to_create_project.tools.pdf.python_langchain_update_pdf import PythonLangchainUpdatePdf
from helpers.helper_file import HelperFile


class PythonLangchainTools:

    def invoke(
        self, 
        full_path,
        singular_name,
        plural_name,
        singular_first_camel,
        plural_first_camel,
        singular_name_snake,
        plural_name_snake
    ):
        
        self.create_init(full_path, plural_name_snake)
        
        self.create_tool_py(full_path, plural_name_snake)
        
        
        #========================================
        # FILES
        #========================================
        # Tool Glob
        obj = PythonLangchainGlob()
        obj.invoke(full_path, plural_name_snake)
        
        # List File
        obj = PythonLangchainListFiles()
        obj.invoke(full_path, plural_name_snake)
        
        # Read File
        obj = PythonLangchainReadFile()
        obj.invoke(full_path, plural_name_snake)

        
        # Search File
        obj = PythonLangchainSearchFile()
        obj.invoke(full_path, plural_name_snake)
        
        
        # Write file
        obj = PythonLangchainWriteFile()
        obj.invoke(full_path, plural_name_snake)
        
        
        
        #========================================
        # CONSOLE
        #========================================
        # Run Bash
        obj = PythonLangchainRunBash()
        obj.invoke(full_path, plural_name_snake)
        
        
        
        #========================================
        # PDF
        #========================================
        # Web Search 
        obj = PythonLangchainWebSearch()
        obj.invoke(full_path, plural_name_snake)
        
        
        
        
        #========================================
        # IMAGE
        #========================================
        # Read Image
        obj = PythonLangchainReadImage()
        obj.invoke(full_path, plural_name_snake)
        
        
        
        #========================================
        # PDF
        #========================================
        
        # Helper PDF
        obj = PythonLangchainHelperPdf()
        obj.invoke(full_path, plural_name_snake)

        # Create PDF
        obj = PythonLangchainCreatePdf()
        obj.invoke(full_path, plural_name_snake)

        # Read PDF
        obj = PythonLangchainReadPdf()
        obj.invoke(full_path, plural_name_snake)

        # Update PDF
        obj = PythonLangchainUpdatePdf()
        obj.invoke(full_path, plural_name_snake)

        # Delete PDF
        obj = PythonLangchainDeletePdf()
        obj.invoke(full_path, plural_name_snake)

        # Merge PDF
        obj = PythonLangchainMergePdf()
        obj.invoke(full_path, plural_name_snake)

        # Split PDF
        obj = PythonLangchainSplitPdf()
        obj.invoke(full_path, plural_name_snake)

        # Extract PDF
        obj = PythonLangchainExtractPdf()
        obj.invoke(full_path, plural_name_snake)

        # Rotate PDF
        obj = PythonLangchainRotatePdf()
        obj.invoke(full_path, plural_name_snake)

        # Compress PDF
        obj = PythonLangchainCompressPdf()
        obj.invoke(full_path, plural_name_snake)

        # Protect PDF
        obj = PythonLangchainProtectPdf()
        obj.invoke(full_path, plural_name_snake)

        # PDF To Image
        obj = PythonLangchainPdfToImage()
        obj.invoke(full_path, plural_name_snake)

        # Image To PDF
        obj = PythonLangchainImageToPdf()
        obj.invoke(full_path, plural_name_snake)

        # PDF Info
        obj = PythonLangchainPdfInfo()
        obj.invoke(full_path, plural_name_snake)
        
        



    def create_init(self, full_path, plural_name_snake):
        """
        Genera el archivo.
        """

        folder_path = os.path.join(full_path, plural_name_snake, "tools")

        content = r''''''

        # Crear el archivo
        HelperFile.write(
            folder_path=folder_path,
            file_name="__init__.py",
            content=content
        )
        
        
        

    def create_tool_py(self, full_path, plural_name_snake):
        """
        Genera el archivo.
        """
    
        folder_path = os.path.join(full_path, plural_name_snake, "tools")
    
        content = r'''
from abc import ABC, abstractmethod
from pathlib import Path
import json

PROJECT_ROOT = Path(__file__).resolve().parent.parent


class Tool(ABC):
    """Contract shared by tools and adapter for the existing LangChain client."""
    
    def __init__(self, working_directory: str | Path | None = None):
        self.working_directory = Path(working_directory or PROJECT_ROOT).resolve()

    @abstractmethod
    def definition(self) -> dict:
        pass

    @abstractmethod
    def use(self, arguments: dict | None = None) -> str:
        pass

    def path(self, value: str) -> Path:
        if "\0" in value or "://" in value:
            raise ValueError("Solo se admiten rutas locales")
        path = Path(value).expanduser()
        return path if path.is_absolute() else self.working_directory / path

    def validate(self, arguments: dict | None) -> dict:
        arguments = {} if arguments is None else arguments
        if not isinstance(arguments, dict):
            raise ValueError("Los argumentos deben ser un objeto")
        properties = self.definition()["parameters"]["properties"]
        if arguments.keys() != properties.keys():
            raise ValueError("Argumentos esperados: " + ", ".join(properties))
        for key, value in arguments.items():
            if not isinstance(value, str) or (key != "content" and not value.strip()):
                raise ValueError(f"{key} debe ser una cadena" + ("" if key == "content" else " no vacía"))
        return arguments

    def as_langchain_tool(self):
        from langchain_core.tools import StructuredTool

        definition = self.definition()

        def invoke(**arguments):

            tool_name = definition["name"]

            print(f"\n🔧 Ejecutando tool: {tool_name}")
            print(f"📥 Argumentos: {json.dumps(arguments, ensure_ascii=False)}")

            try:
                result = self.use(arguments)
                print(f"✅ Tool finalizada: {tool_name}")
                return result
            except Exception as error:
                return json.dumps({"error": str(error)}, ensure_ascii=False)

        return StructuredTool.from_function(
            func=invoke,
            name=definition["name"],
            description=definition["description"],
            args_schema=definition["parameters"],
            infer_schema=False,
        )


def definition(name: str, description: str, properties: dict) -> dict:
    return {
        "type": "function", "name": name, "description": description,
        "parameters": {
            "type": "object",
            "properties": {key: {"type": "string", "description": text} for key, text in properties.items()},
            "required": list(properties), "additionalProperties": False,
        },
        "strict": True,
    }
    
'''
    
        # Crear el archivo
        HelperFile.write(
            folder_path=folder_path,
            file_name="tool.py",
            content=content
        )
        
        
        
    