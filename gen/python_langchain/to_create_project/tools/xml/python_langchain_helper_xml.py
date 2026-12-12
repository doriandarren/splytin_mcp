import os
from helpers.helper_file import HelperFile


class PythonLangchainHelperXml:

    def invoke(self, full_path, plural_name_snake):
        """Genera el archivo helper_xml.py."""

        folder_path = os.path.join(full_path, plural_name_snake, "tools", "xml")

        content = r'''import re
import xml.etree.ElementTree as ET


class _NoDtd(ET.TreeBuilder):
    def doctype(self, name, pubid, system):
        raise ValueError("DTD y entidades personalizadas no permitidas.")


class HelperXml:
    @staticmethod
    def parse(path):
        return ET.parse(path, parser=ET.XMLParser(target=_NoDtd()))

    @staticmethod
    def tag(value: str) -> str:
        if not re.fullmatch(r"[A-Za-z_][A-Za-z0-9_.-]*", value):
            raise ValueError("Nombre de etiqueta XML simple inválido.")
        return value
'''

        content = content.replace(
            "__PLURAL_NAME_SNAKE__",
            plural_name_snake,
        )

        HelperFile.write(
            folder_path=folder_path,
            file_name="helper_xml.py",
            content=content,
        )
