import os
from helpers.helper_file import HelperFile


class PythonLangchainSplitPdf:

    def invoke(self, full_path, plural_name_snake):
        """
        Genera el archivo split_pdf.py.
        """

        folder_path = os.path.join(full_path, plural_name_snake, "tools", "pdf")

        content = r'''from pathlib import Path

import pymupdf
from langchain_core.tools import BaseTool, StructuredTool

from __PLURAL_NAME_SNAKE__.helpers.helper_pdf import HelperPdf


class SplitPdf:

    def invoke(self, path: str, output_dir: str, pages_per_file: int = 1) -> str:
        """Divide un PDF en bloques de páginas consecutivas."""
        try:
            if not 1 <= pages_per_file <= HelperPdf.MAX_PAGES:
                raise ValueError("pages_per_file debe estar entre 1 y 1000.")
            source = HelperPdf.input_file(path)
            directory = HelperPdf.resolve(output_dir)
            outputs: list[tuple[Path, bytes]] = []
            total_bytes = 0
            with HelperPdf.open_pdf(source) as document:
                count = (document.page_count + pages_per_file - 1) // pages_per_file
                if count > 100:
                    raise ValueError("La división produciría más de 100 archivos.")
                for number, start in enumerate(range(0, document.page_count, pages_per_file), 1):
                    end = min(start + pages_per_file - 1, document.page_count - 1)
                    output = HelperPdf.output_file(directory / f"{source.stem}_part_{number:03d}.pdf")
                    with pymupdf.open() as part:
                        part.insert_pdf(document, from_page=start, to_page=end)
                        data = HelperPdf.document_bytes(part, garbage=3, deflate=True)
                    total_bytes += len(data)
                    if total_bytes > HelperPdf.MAX_OUTPUT_BYTES:
                        raise ValueError("Los archivos de salida superan 200 MiB.")
                    outputs.append((output, data))
            HelperPdf.write_outputs(outputs)
            return f"PDF dividido: {len(outputs)} archivos en {directory}\n" + "\n".join(str(p) for p, _ in outputs[:10]) + ("\n[Se muestran los primeros 10 archivos.]" if len(outputs) > 10 else "")
        except Exception as error:
            return HelperPdf.report_error("split_pdf", error)

    def as_langchain_tool(self) -> BaseTool:
        return StructuredTool.from_function(
            func=self.invoke,
            name='split_pdf',
            description='Divide un PDF en archivos de pages_per_file páginas (por defecto 1). output_dir indica la carpeta de destino. Conserva el original, máximo 100 archivos por operación y sin sobrescribir.',
        )
'''

        content = content.replace(
            "__PLURAL_NAME_SNAKE__",
            plural_name_snake,
        )

        # Crear el archivo
        HelperFile.write(
            folder_path=folder_path,
            file_name="split_pdf.py",
            content=content,
        )
