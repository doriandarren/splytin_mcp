import os
import platform
from gen.python_django.helpers.helper_dj_virtual_env import HelperDjVirtualEnv
from helpers.helper_file import HelperFile
from helpers.helper_print import HelperPrint


class PythonLangchainByCommandLine:

    def invoke(self, full_path):
        self.create_folder(full_path)

        # Crear entorno virtual
        self.create_virtualenv(full_path)
        venv_python = HelperDjVirtualEnv.get_venv_python(full_path)
        self.update_pip(full_path, venv_python)

        return venv_python



    def create_folder(self, full_path):
        os.makedirs(full_path, exist_ok=True)


    def create_virtualenv(self, full_path):
        HelperPrint.print_cyan("Creando entorno virtual (.venv)...")
        cmd = "python3 -m venv .venv" if platform.system() != "Windows" else "python -m venv .venv"
        HelperPrint.run_command(cmd, cwd=full_path)
        HelperPrint.print_green("Entorno virtual creado correctamente.")



    def update_pip(self, full_path, venv_python):
        HelperPrint.print_cyan("Actualizando PIP...")
        HelperPrint.run_command(f'"{venv_python}" -m pip install --upgrade pip', cwd=full_path)
        HelperPrint.print_green("PIP actualizado correctamente.")