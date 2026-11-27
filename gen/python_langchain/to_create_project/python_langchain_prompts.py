import os
from helpers.helper_file import HelperFile


class PythonLangchainPrompts:
    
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

        self.create_init(
            full_path,
            singular_name,
            plural_name,
            singular_first_camel,
            plural_first_camel,
            singular_name_snake,
            plural_name_snake
        )


        self.create_setting_py(
            full_path,
            singular_name,
            plural_name,
            singular_first_camel,
            plural_first_camel,
            singular_name_snake,
            plural_name_snake
        )




    def create_init(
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

        folder_path = os.path.join(full_path, plural_name_snake, "prompts")

        content = r''''''

        # Crear el archivo
        HelperFile.write(
            folder_path=folder_path,
            file_name="__init__.py",
            content=content
        )





    def create_setting_py(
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

        folder_path = os.path.join(full_path, plural_name_snake, "prompts")

        content = f'''# {plural_name_snake}/prompts/chat_prompt.py
class ChatPrompt:

    @staticmethod
    def invoke() -> str:

        return """
        Eres un asistente de inteligencia artificial.

        Reglas:

        - Responde de forma clara, precisa y concisa.
        - No inventes información.
        - Si desconoces la respuesta, indícalo.
        - Sigue las instrucciones proporcionadas por el usuario.
        - Evita información innecesaria.

        Responde en español.
        """
'''

            # Crear el archivo


        HelperFile.write(
            folder_path=folder_path,
            file_name="chat_prompt.py",
            content=content
        )