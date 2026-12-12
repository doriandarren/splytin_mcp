import os
from helpers.helper_file import HelperFile


class PythonLangchainCreateJson:

    def invoke(self, full_path, plural_name_snake):
        """Genera el archivo create_json.py."""

        folder_path = os.path.join(full_path, plural_name_snake, "tools", "json")

        content = r'''import json
from __PLURAL_NAME_SNAKE__.tools.tool import Tool
from __PLURAL_NAME_SNAKE__.tools.common.helper_document import HelperDocument


class CreateJson(Tool):

    NAME = 'create_json'
    DESCRIPTION = 'Crea JSON UTF-8 nuevo a partir de objeto o lista.'

    def invoke(self, output_path: str, data: dict | list) -> str:
        payload = json.dumps(data, ensure_ascii=False, indent=2, allow_nan=False).encode("utf-8")
        return HelperDocument.save_bytes(self.path(output_path), payload, ".json")
'''

        content = content.replace(
            "__PLURAL_NAME_SNAKE__",
            plural_name_snake,
        )

        HelperFile.write(
            folder_path=folder_path,
            file_name="create_json.py",
            content=content,
        )
