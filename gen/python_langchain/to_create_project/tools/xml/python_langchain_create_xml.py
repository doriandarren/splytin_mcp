import os
from helpers.helper_file import HelperFile


class PythonLangchainCreateXml:

    def invoke(self, full_path, plural_name_snake):
        """Genera el archivo create_xml.py."""

        folder_path = os.path.join(full_path, plural_name_snake, "tools", "xml")

        content = r'''import xml.etree.ElementTree as ET
from __PLURAL_NAME_SNAKE__.tools.xml.helper_xml import HelperXml
from __PLURAL_NAME_SNAKE__.tools.tool import Tool
from __PLURAL_NAME_SNAKE__.tools.common.helper_document import HelperDocument


class CreateXml(Tool):

    NAME = 'create_xml'
    DESCRIPTION = 'Crea XML nuevo con raíz y elementos hijos de texto. No admite DTD ni namespaces al crear.'

    def invoke(self, output_path: str, root_tag: str, elements: dict[str, str]) -> str:
        root = ET.Element(HelperXml.tag(root_tag))
        for key, value in elements.items():
            ET.SubElement(root, HelperXml.tag(key)).text = value
        return HelperDocument.save_bytes(self.path(output_path), ET.tostring(root, encoding="utf-8", xml_declaration=True), ".xml")
'''

        content = content.replace(
            "__PLURAL_NAME_SNAKE__",
            plural_name_snake,
        )

        HelperFile.write(
            folder_path=folder_path,
            file_name="create_xml.py",
            content=content,
        )
