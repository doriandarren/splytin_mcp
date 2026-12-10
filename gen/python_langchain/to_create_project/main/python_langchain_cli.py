import os
from helpers.helper_file import HelperFile


class PythonLangchainCli:
    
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
        """
        Genera el archivo.
        """

        folder_path = os.path.join(full_path, plural_name_snake)

        content = f'''# {plural_name_snake}/cli.py
from {plural_name_snake}.{singular_name_snake}_start import {singular_name}Start

class Cli:

    def invoke(self):
        """
        Genera el archivo.
        """
        obj = {singular_name}Start()
        obj.invoke()


if __name__ == '__main__':
    obj = Cli()
    obj.invoke()'''

        # Crear el archivo
        HelperFile.write(
            folder_path=folder_path,
            file_name=f"cli.py",
            content=content
        )