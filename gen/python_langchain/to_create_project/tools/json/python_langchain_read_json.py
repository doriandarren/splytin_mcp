import os
from helpers.helper_file import HelperFile


class PythonLangchainReadJson:

    def invoke(self, full_path, plural_name_snake):
        """Genera el archivo read_json.py."""

        folder_path = os.path.join(full_path, plural_name_snake, "tools", "json")

        content = r'''import json
from __PLURAL_NAME_SNAKE__.tools.tool import Tool
from __PLURAL_NAME_SNAKE__.tools.common.helper_document import HelperDocument


class ReadJson(Tool):

    NAME = 'read_json'
    DESCRIPTION = 'Lee JSON completo o una clave de primer nivel; devuelve texto paginado por caracteres.'

    def invoke(self, path: str, key: str = "", offset: int = 0, limit: int = 6000) -> str:
        source = HelperDocument.input_file(self.path(path), ".json")
        data = json.loads(source.read_text(encoding="utf-8-sig"))
        if key:
            if not isinstance(data, dict) or key not in data:
                raise KeyError(key)
            data = data[key]
        return HelperDocument.text_chunk(json.dumps(data, ensure_ascii=False, indent=2, allow_nan=False), offset, limit)
'''

        content = content.replace(
            "__PLURAL_NAME_SNAKE__",
            plural_name_snake,
        )

        HelperFile.write(
            folder_path=folder_path,
            file_name="read_json.py",
            content=content,
        )
