import os
from helpers.helper_file import HelperFile


class PythonLangchainUpdateXml:

    def invoke(self, full_path, plural_name_snake):
        """Genera el archivo update_xml.py."""

        folder_path = os.path.join(full_path, plural_name_snake, "tools", "xml")

        content = r'''import xml.etree.ElementTree as ET
from __PLURAL_NAME_SNAKE__.tools.xml.helper_xml import HelperXml
from __PLURAL_NAME_SNAKE__.tools.tool import Tool
from __PLURAL_NAME_SNAKE__.tools.common.helper_document import HelperDocument


class UpdateXml(Tool):

    NAME = 'update_xml'
    DESCRIPTION = 'Actualiza texto de un único elemento XML seleccionado por ruta ElementTree; guarda copia.'

    def invoke(self, path: str, output_path: str, element_path: str, text: str) -> str:
        tree = HelperXml.parse(HelperDocument.input_file(self.path(path), ".xml"))
        items = tree.getroot().findall(element_path)
        if len(items) != 1:
            raise ValueError("La ruta debe seleccionar exactamente un elemento.")
        items[0].text = text
        return HelperDocument.save_bytes(self.path(output_path), ET.tostring(tree.getroot(), encoding="utf-8", xml_declaration=True), ".xml")
'''

        content = content.replace(
            "__PLURAL_NAME_SNAKE__",
            plural_name_snake,
        )

        HelperFile.write(
            folder_path=folder_path,
            file_name="update_xml.py",
            content=content,
        )
