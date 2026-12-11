import os
from helpers.helper_file import HelperFile


class PythonLangchainRunBash:

    def invoke(self, full_path, plural_name_snake):
        """
        Genera el archivo.
        """

        folder_path = os.path.join(full_path, plural_name_snake, "tools", "console")

        content = r'''import json
import os
import signal
import platform
import subprocess

from __PLURAL_NAME_SNAKE__.tools.tool import Tool


class RunBash(Tool):

    TIMEOUT = 180

    SYSTEM = platform.system()
    SHELL = "PowerShell" if SYSTEM == "Windows" else "Bash"

    NAME = "run_bash"

    DESCRIPTION = (
        f"Ejecuta comandos {SHELL} en el proyecto. "
        f"Sistema operativo cliente: {SYSTEM}. "
        "Permite crear proyectos, instalar dependencias "
        "y ejecutar comandos en modo no interactivo. "
        "Utiliza comandos compatibles con el sistema operativo. "
        f"Tiempo máximo: {TIMEOUT} segundos."
    )

    def invoke(self, command: str) -> str:
        """
        Ejecuta un comando en el sistema operativo cliente.
        """

        if not command.strip():
            raise ValueError("El comando no puede estar vacío.")

        is_windows = self.SYSTEM == "Windows"

        # Variables de entorno
        env = os.environ.copy()
        env["CI"] = "1"
        env["npm_config_yes"] = "true"
        env["PYTHONIOENCODING"] = "utf-8"

        # Configurar intérprete según el sistema operativo
        if is_windows:

            shell_command = [
                "powershell.exe",
                "-NoLogo",
                "-NoProfile",
                "-NonInteractive",
                "-Command",
                (
                    "[Console]::OutputEncoding = "
                    "[System.Text.Encoding]::UTF8; "
                    "$OutputEncoding = "
                    "[System.Text.Encoding]::UTF8; "
                    "$ErrorActionPreference = 'Stop'; "
                    + command
                ),
            ]

        else:

            shell_command = [
                "bash",
                "-c",
                command,
            ]

        try:

            # Ejecutar comando
            process = subprocess.Popen(
                shell_command,
                cwd=self.working_directory,
                stdout=subprocess.PIPE,
                stderr=subprocess.PIPE,
                stdin=subprocess.DEVNULL,
                start_new_session=not is_windows,
                env=env,
            )

            timed_out = False

            try:

                stdout, stderr = process.communicate(
                    timeout=self.TIMEOUT
                )

            except subprocess.TimeoutExpired:

                timed_out = True

                # Finalizar proceso y sus hijos
                if is_windows:

                    subprocess.run(
                        [
                            "taskkill",
                            "/F",
                            "/T",
                            "/PID",
                            str(process.pid),
                        ],
                        stdout=subprocess.DEVNULL,
                        stderr=subprocess.DEVNULL,
                    )

                    if process.poll() is None:
                        process.kill()

                else:

                    try:

                        os.killpg(
                            process.pid,
                            signal.SIGKILL,
                        )

                    except ProcessLookupError:
                        pass

                stdout, stderr = process.communicate()

            # Devolver resultado
            return json.dumps(
                {
                    "command": command,
                    "os": self.SYSTEM,
                    "shell": self.SHELL,
                    "working_directory": str(
                        self.working_directory
                    ),
                    "stdout": stdout.decode(
                        "utf-8", errors="replace"
                    ),
                    "stderr": stderr.decode(
                        "utf-8", errors="replace"
                    ),
                    "exit_code": process.returncode,
                    "timed_out": timed_out,
                    "success": (
                        process.returncode == 0
                        and not timed_out
                    ),
                },
                ensure_ascii=False,
            )

        except Exception as error:

            return json.dumps(
                {
                    "command": command,
                    "os": self.SYSTEM,
                    "success": False,
                    "error": str(error),
                },
                ensure_ascii=False,
            )
'''

        
        content = content.replace("__PLURAL_NAME_SNAKE__", plural_name_snake)

        # Crear el archivo
        HelperFile.write(
            folder_path=folder_path,
            file_name="run_bash.py",
            content=content
        )