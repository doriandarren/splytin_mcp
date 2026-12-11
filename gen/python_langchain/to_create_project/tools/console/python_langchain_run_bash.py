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

from .tool import Tool, definition


class RunBash(Tool):

    TIMEOUT = 180

    def definition(self) -> dict:

        is_windows = platform.system() == "Windows"
        shell = "PowerShell" if is_windows else "Bash"

        return definition(
            "run_bash",
            f"Ejecuta comandos {shell} en el proyecto. "
            f"Sistema operativo cliente: {platform.system()}. "
            "Permite crear proyectos, instalar dependencias "
            "y ejecutar comandos en modo no interactivo. "
            "Utiliza comandos compatibles con el sistema operativo. "
            "Tiempo máximo: 180 segundos.",
            {
                "command": f"Comando {shell} que se ejecutará."
            },
        )

    def use(self, arguments: dict | None = None) -> str:

        arguments = self.validate(arguments)
        command = arguments["command"]

        is_windows = platform.system() == "Windows"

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

            return json.dumps(
                {
                    "command": command,
                    "os": platform.system(),
                    "shell": "PowerShell" if is_windows else "Bash",
                    "working_directory": str(self.working_directory),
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
                    "os": platform.system(),
                    "success": False,
                    "error": str(error),
                },
                ensure_ascii=False,
            )
'''

        # Crear el archivo
        HelperFile.write(
            folder_path=folder_path,
            file_name="run_bash.py",
            content=content
        )