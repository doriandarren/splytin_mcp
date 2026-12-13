import os
from helpers.helper_file import HelperFile
from helpers.helper_print import HelperPrint


class PythonLangchainRequirements:

    def invoke(self, full_path, venv_python):
        HelperPrint.run_command(f'"{venv_python}" -m pip freeze > requirements.txt', cwd=full_path)
        HelperPrint.print_green("Requirements actualizado correctamente.")