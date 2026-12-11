import os
from helpers.helper_file import HelperFile


class PythonLangchainWebSearch:

    def invoke(self, full_path, plural_name_snake):
        """
        Genera el archivo.
        """

        folder_path = os.path.join(full_path, plural_name_snake, "tools", "internet")

        content = r'''
from ddgs import DDGS
from __PLURAL_NAME_SNAKE__.tools.tool import Tool, definition


class WebSearch(Tool):

    def definition(self) -> dict:
        return definition(
            "web_search",
            "Busca información actualizada en Internet. "
            "Utiliza esta herramienta para noticias, documentación, "
            "eventos actuales o preguntas que necesiten información "
            "externa o reciente.",
            {
                "query": "Texto que se desea buscar en Internet."
            }
        )

    def use(self, arguments: dict | None = None) -> str:
        arguments = self.validate(arguments)

        query = arguments["query"].strip()

        if not query:
            raise ValueError("query no puede estar vacío")

        try:
            results = DDGS().text(
                query,
                max_results=5
            )

            if not results:
                return "No se encontraron resultados."

            output = []

            for item in results:
                output.append(
                    f"Título: {item.get('title', '')}\n"
                    f"URL: {item.get('href', '')}\n"
                    f"Descripción: {item.get('body', '')}"
                )

            return "\n\n".join(output)

        except Exception as error:
            return f"Error al buscar en Internet: {error}"
'''

        content = content.replace("__PLURAL_NAME_SNAKE__", plural_name_snake)

        # Crear el archivo
        HelperFile.write(
            folder_path=folder_path,
            file_name="web_search.py",
            content=content
        )