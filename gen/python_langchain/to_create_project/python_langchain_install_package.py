from helpers.helper_print import HelperPrint


class PythonLangchainInstallPackage:


    def invoke(self, full_path, venv_python):
        """
        Genera el archivo.
        """
        self.install(full_path, venv_python)
    
    
        
    def install(self, full_path, venv_python):

        HelperPrint.print_cyan("Instalando Packages...")

        packages = [
            "langchain",
            "langchain-ollama",
            "ddgs",
            "python-dotenv",
            "rich",
            "prompt-toolkit",
            "Pillow",
            "PyMuPDF",
            "python-docx",
            "openpyxl",
            "python-pptx",
            "httpx",
        ]

        HelperPrint.run_command(
            f'"{venv_python}" -m pip install --upgrade pip',
            cwd=full_path
        )

        HelperPrint.run_command(
            f'"{venv_python}" -m pip install -U {" ".join(packages)}',
            cwd=full_path
        )

        HelperPrint.print_green("Packages instalados correctamente.")
    
    