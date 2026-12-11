import os
from helpers.helper_file import HelperFile


class PythonLangchainPdfToImage:

    def invoke(self, full_path, plural_name_snake):
        """
        Genera el archivo pdf_to_image.py.
        """

        folder_path = os.path.join(full_path, plural_name_snake, "tools", "pdf")

        content = r'''from pathlib import Path

import pymupdf
from langchain_core.tools import BaseTool, StructuredTool

from __PLURAL_NAME_SNAKE__.helpers.helper_pdf import HelperPdf


class PdfToImage:

    def invoke(self, path: str, output_dir: str, start_page: int = 1, end_page: int = 0, dpi: int = 150) -> str:
        """Renderiza las páginas solicitadas como PNG."""
        try:
            if not 72 <= dpi <= 300:
                raise ValueError("dpi debe estar entre 72 y 300.")
            source = HelperPdf.input_file(path)
            directory = HelperPdf.resolve(output_dir)
            outputs: list[tuple[Path, bytes]] = []
            total_bytes = 0
            with HelperPdf.open_pdf(source) as document:
                end = document.page_count if end_page == 0 else end_page
                if not 1 <= start_page <= end <= document.page_count:
                    raise ValueError("Intervalo de páginas inválido.")
                if end - start_page + 1 > 20:
                    raise ValueError("Renderiza como máximo 20 páginas por consulta.")
                for number in range(start_page, end + 1):
                    output = HelperPdf.output_file(directory / f"{source.stem}_page_{number:04d}.png", ".png")
                    page = document[number - 1]
                    pixels = (page.rect.width * dpi / 72) * (page.rect.height * dpi / 72)
                    if pixels > 40_000_000:
                        raise ValueError(f"La página {number} supera 40 megapíxeles. Reduce el DPI.")
                    pixmap = page.get_pixmap(dpi=dpi, colorspace=pymupdf.csRGB, alpha=False)
                    data = pixmap.tobytes("png")
                    total_bytes += len(data)
                    if total_bytes > HelperPdf.MAX_OUTPUT_BYTES:
                        raise ValueError("Las imágenes superan 200 MiB.")
                    outputs.append((output, data))
            HelperPdf.write_outputs(outputs)
            return f"Páginas convertidas: {len(outputs)}\n" + "\n".join(str(p) for p, _ in outputs)
        except Exception as error:
            return HelperPdf.report_error("pdf_to_image", error)

    def as_langchain_tool(self) -> BaseTool:
        return StructuredTool.from_function(
            func=self.invoke,
            name='pdf_to_image',
            description='Renderiza páginas de un PDF en imágenes PNG, dentro de output_dir. start_page/end_page empiezan en 1; end_page=0 significa hasta el final. dpi entre 72 y 300. Máximo 20 páginas por operación. Útil antes de read_image para páginas escaneadas o gráficos. No realiza OCR por sí sola.',
        )
'''

        content = content.replace(
            "__PLURAL_NAME_SNAKE__",
            plural_name_snake,
        )

        # Crear el archivo
        HelperFile.write(
            folder_path=folder_path,
            file_name="pdf_to_image.py",
            content=content,
        )
