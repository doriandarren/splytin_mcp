import os
from helpers.helper_file import HelperFile


class PythonLangchainUpdatePowerpoint:

    def invoke(self, full_path, plural_name_snake):
        """Genera el archivo update_powerpoint.py."""

        folder_path = os.path.join(full_path, plural_name_snake, "tools", "powerpoint")

        content = r'''from pptx import Presentation
from pptx.util import Inches, Pt
from __PLURAL_NAME_SNAKE__.tools.tool import Tool
from __PLURAL_NAME_SNAKE__.tools.common.helper_document import HelperDocument


class UpdatePowerpoint(Tool):

    NAME = 'update_powerpoint'
    DESCRIPTION = 'Añade una diapositiva de título y viñetas a una copia PPTX.'

    def invoke(self, path: str, output_path: str, title: str, bullets: list[str]) -> str:
        prs = Presentation(HelperDocument.input_file(self.path(path), ".pptx"))
        # Diseño en blanco, independiente de los placeholders de la plantilla original.
        slide = prs.slides.add_slide(prs.slide_layouts[6] if len(prs.slide_layouts) > 6 else prs.slide_layouts[-1])
        box = slide.shapes.add_textbox(Inches(0.5), Inches(0.4), prs.slide_width-Inches(1), Inches(1))
        box.text_frame.text = title
        box.text_frame.paragraphs[0].font.size = Pt(30)
        body = slide.shapes.add_textbox(Inches(0.5), Inches(1.5), prs.slide_width-Inches(1), prs.slide_height-Inches(2))
        body.text_frame.word_wrap = True
        for index, bullet in enumerate(bullets):
            paragraph = body.text_frame.paragraphs[0] if index == 0 else body.text_frame.add_paragraph()
            paragraph.text = "• " + bullet
            paragraph.font.size = Pt(18)
        return HelperDocument.save_office(prs, self.path(output_path), ".pptx")
'''

        content = content.replace(
            "__PLURAL_NAME_SNAKE__",
            plural_name_snake,
        )

        HelperFile.write(
            folder_path=folder_path,
            file_name="update_powerpoint.py",
            content=content,
        )
