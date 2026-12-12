import os
from helpers.helper_file import HelperFile


class PythonLangchainCreatePowerpoint:

    def invoke(self, full_path, plural_name_snake):
        """Genera el archivo create_powerpoint.py."""

        folder_path = os.path.join(full_path, plural_name_snake, "tools", "powerpoint")

        content = r'''from pptx import Presentation
from __PLURAL_NAME_SNAKE__.tools.tool import Tool
from __PLURAL_NAME_SNAKE__.tools.common.helper_document import HelperDocument


class CreatePowerpoint(Tool):

    NAME = 'create_powerpoint'
    DESCRIPTION = 'Crea PPTX nuevo con portada y diapositivas de título y viñetas. Cada slide contiene title y bullets.'

    def invoke(self, output_path: str, title: str, slides: list[dict]) -> str:
        if len(slides) > 50:
            raise ValueError("Máximo 50 diapositivas.")
        prs = Presentation()
        cover = prs.slides.add_slide(prs.slide_layouts[0])
        cover.shapes.title.text = title
        for data in slides:
            if not isinstance(data.get("title"), str) or not isinstance(data.get("bullets"), list) or not all(isinstance(x, str) for x in data["bullets"]):
                raise ValueError("Cada diapositiva requiere title y bullets (lista de texto).")
            slide = prs.slides.add_slide(prs.slide_layouts[1])
            slide.shapes.title.text = data["title"]
            frame = slide.placeholders[1].text_frame
            frame.clear()
            for index, bullet in enumerate(data["bullets"]):
                paragraph = frame.paragraphs[0] if index == 0 else frame.add_paragraph()
                paragraph.text = bullet
        return HelperDocument.save_office(prs, self.path(output_path), ".pptx")
'''

        content = content.replace(
            "__PLURAL_NAME_SNAKE__",
            plural_name_snake,
        )

        HelperFile.write(
            folder_path=folder_path,
            file_name="create_powerpoint.py",
            content=content,
        )
