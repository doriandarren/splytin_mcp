import os
from helpers.helper_file import HelperFile


class PythonLangchainUpdateJson:

    def invoke(self, full_path, plural_name_snake):
        """Genera el archivo update_json.py."""

        folder_path = os.path.join(full_path, plural_name_snake, "tools", "json")

        content = r'''import json
from __PLURAL_NAME_SNAKE__.tools.tool import Tool
from __PLURAL_NAME_SNAKE__.tools.common.helper_document import HelperDocument


class UpdateJson(Tool):

    NAME = 'update_json'
    DESCRIPTION = 'Actualiza claves de primer nivel de un objeto JSON y guarda una copia; no realiza fusión profunda.'

    def invoke(self, path: str, output_path: str, updates: dict) -> str:
        source = HelperDocument.input_file(self.path(path), ".json")
        data = json.loads(source.read_text(encoding="utf-8-sig"))
        if not isinstance(data, dict):
            raise ValueError("La raíz debe ser un objeto JSON.")
        data.update(updates)
        return HelperDocument.save_bytes(self.path(output_path), json.dumps(data, ensure_ascii=False, indent=2, allow_nan=False).encode("utf-8"), ".json")
'''

        content = content.replace(
            "__PLURAL_NAME_SNAKE__",
            plural_name_snake,
        )

        HelperFile.write(
            folder_path=folder_path,
            file_name="update_json.py",
            content=content,
        )
