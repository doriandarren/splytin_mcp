import os
from helpers.helper_file import HelperFile


class PythonLangchainTodoMd:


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

        content = f'''
# Run

```sh

python -m {plural_name_snake}.cli

```

'''

        # Crear el archivo
        HelperFile.write(
            folder_path=folder_path,
            file_name="todo.md",
            content=content
        )