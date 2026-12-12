import os
from helpers.helper_file import HelperFile


class PythonLangchainReadPowerpoint:

    def invoke(self, full_path, plural_name_snake):
        """Genera el archivo read_powerpoint.py."""

        folder_path = os.path.join(full_path, plural_name_snake, "tools", "powerpoint")

        content = r'''from pptx import Presentation
from __PLURAL_NAME_SNAKE__.tools.tool import Tool
from __PLURAL_NAME_SNAKE__.tools.common.helper_document import HelperDocument


class ReadPowerpoint(Tool):

    NAME = 'read_powerpoint'
    DESCRIPTION = 'Lee textos y tablas de un intervalo de diapositivas PPTX (desde 1), con paginación por caracteres; no interpreta imágenes.'

    def invoke(self, path: str, start_slide: int = 1, end_slide: int = 0, offset: int = 0, limit: int = 6000) -> str:
        prs = Presentation(HelperDocument.input_file(self.path(path), ".pptx"))
        end_slide = end_slide or len(prs.slides)
        if not 1 <= start_slide <= end_slide <= len(prs.slides):
            raise ValueError("Intervalo de diapositivas inválido.")
        parts = []
        for index in range(start_slide-1, end_slide):
            parts.append(f"[Diapositiva {index+1}]")
            for shape in prs.slides[index].shapes:
                if shape.has_text_frame:
                    parts.append(shape.text)
                if shape.has_table:
                    parts.extend(" | ".join(cell.text for cell in row.cells) for row in shape.table.rows)
        return HelperDocument.text_chunk("\n".join(parts), offset, limit)
'''

        content = content.replace(
            "__PLURAL_NAME_SNAKE__",
            plural_name_snake,
        )

        HelperFile.write(
            folder_path=folder_path,
            file_name="read_powerpoint.py",
            content=content,
        )
