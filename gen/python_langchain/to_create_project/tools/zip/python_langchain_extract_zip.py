import os
from helpers.helper_file import HelperFile


class PythonLangchainExtractZip:

    def invoke(self, full_path, plural_name_snake):
        """Genera el archivo extract_zip.py."""

        folder_path = os.path.join(full_path, plural_name_snake, "tools", "zip")

        content = r'''import shutil
import stat
from zipfile import ZipFile
from __PLURAL_NAME_SNAKE__.tools.tool import Tool
from __PLURAL_NAME_SNAKE__.tools.common.helper_document import HelperDocument


class ExtractZip(Tool):

    NAME = 'extract_zip'
    DESCRIPTION = 'Extrae ZIP a un directorio nuevo del proyecto. Rechaza rutas peligrosas, enlaces simbólicos, duplicados y archivos cifrados.'

    def invoke(self, path: str, output_directory: str) -> str:
        source = HelperDocument.input_file(self.path(path), ".zip")
        output = self.path(output_directory)
        if output.exists():
            raise FileExistsError(str(output))
        with ZipFile(source) as archive:
            planned = []
            names = set()
            for item in archive.infolist():
                raw = item.filename
                parts = raw.rstrip("/").split("/")
                mode = (item.external_attr >> 16) & 0xFFFF
                kind = stat.S_IFMT(mode)
                if not raw or any(p in {"", ".", ".."} or ":" in p or "\\" in p or "\0" in p for p in parts) or kind not in {0, stat.S_IFREG, stat.S_IFDIR} or item.flag_bits & 1:
                    raise ValueError(f"Miembro ZIP no permitido: {raw}")
                target = output.joinpath(*parts)
                key = str(target).casefold()
                if key in names:
                    raise ValueError("Miembro duplicado.")
                names.add(key)
                planned.append((item, target))
            output.parent.mkdir(parents=True, exist_ok=True)
            output.mkdir()
            try:
                for item, target in planned:
                    if item.is_dir():
                        target.mkdir(parents=True, exist_ok=True)
                    else:
                        target.parent.mkdir(parents=True, exist_ok=True)
                        with archive.open(item) as src, target.open("xb") as dst:
                            shutil.copyfileobj(src, dst, length=65536)
            except BaseException:
                shutil.rmtree(output)
                raise
        return HelperDocument.result({"success": True, "path": str(output), "entries": len(planned)})
'''

        content = content.replace(
            "__PLURAL_NAME_SNAKE__",
            plural_name_snake,
        )

        HelperFile.write(
            folder_path=folder_path,
            file_name="extract_zip.py",
            content=content,
        )
