import os
from helpers.helper_file import HelperFile


class PythonLangchainReadXml:

    def invoke(self, full_path, plural_name_snake):
        """Genera el archivo read_xml.py."""

        folder_path = os.path.join(full_path, plural_name_snake, "tools", "xml")

        content = r'''import xml.etree.ElementTree as ET
from __PLURAL_NAME_SNAKE__.tools.xml.helper_xml import HelperXml
from __PLURAL_NAME_SNAKE__.tools.tool import Tool
from __PLURAL_NAME_SNAKE__.tools.common.helper_document import HelperDocument


class ReadXml(Tool):

    NAME = 'read_xml'
    DESCRIPTION = 'Lee XML sin DTD; permite seleccionar elementos por ruta ElementTree, devuelve texto paginado.'

    def invoke(self, path: str, element_path: str = "", offset: int = 0, limit: int = 6000) -> str:
        root = HelperXml.parse(HelperDocument.input_file(self.path(path), ".xml")).getroot()
        items = root.findall(element_path) if element_path else [root]
        text = "\n".join(ET.tostring(item, encoding="unicode") for item in items)
        return HelperDocument.text_chunk(text, offset, limit)
'''

        content = content.replace(
            "__PLURAL_NAME_SNAKE__",
            plural_name_snake,
        )

        HelperFile.write(
            folder_path=folder_path,
            file_name="read_xml.py",
            content=content,
        )
