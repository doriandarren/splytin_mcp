import os
from helpers.helper_file import HelperFile


class PythonLangchainHelperPdf:

    def invoke(self, full_path, plural_name_snake):
        """
        Genera el archivo helper_pdf.py.
        """

        folder_path = os.path.join(full_path, plural_name_snake, "helpers")

        content = r'''from html import escape
from io import BytesIO
from pathlib import Path

import pymupdf

from __PLURAL_NAME_SNAKE__.helpers.helper_print import HelperPrint


class HelperPdf:
    """Validación y operaciones comunes de las herramientas PDF."""

    MAX_INPUT_BYTES = 100 * 1024 * 1024
    MAX_OUTPUT_BYTES = 200 * 1024 * 1024
    MAX_PAGES = 1000
    MAX_TEXT_CHARS = 100_000

    @staticmethod
    def root() -> Path:
        # Raíz del proyecto generado, independiente del directorio de ejecución.
        return Path(__file__).resolve().parents[3]

    @classmethod
    def resolve(cls, path: str | Path) -> Path:
        if not str(path).strip():
            raise ValueError("La ruta no puede estar vacía.")

        if "\0" in str(path) or "://" in str(path):
            raise ValueError("Solo se admiten rutas locales.")

        root = cls.root()
        candidate = Path(path).expanduser()
        if not candidate.is_absolute():
            candidate = root / candidate
        candidate = candidate.resolve()

        if not candidate.is_relative_to(root):
            raise PermissionError("Ruta fuera del proyecto autorizado.")

        return candidate

    @classmethod
    def input_file(cls, path: str | Path, pdf: bool = True) -> Path:
        candidate = cls.resolve(path)
        if not candidate.is_file():
            raise FileNotFoundError(f"No existe el archivo: {candidate}")
        if pdf and candidate.suffix.lower() != ".pdf":
            raise ValueError("El archivo debe tener extensión .pdf.")
        size = candidate.stat().st_size
        if not 0 < size <= cls.MAX_INPUT_BYTES:
            raise ValueError("Archivo vacío o superior a 100 MiB.")
        return candidate

    @classmethod
    def output_file(cls, path: str | Path, suffix: str = ".pdf") -> Path:
        candidate = cls.resolve(path)
        if candidate.suffix.lower() != suffix:
            raise ValueError(f"La salida debe tener extensión {suffix}.")
        if candidate.exists() or candidate.is_symlink():
            raise FileExistsError(f"La salida ya existe: {candidate}")
        return candidate

    @classmethod
    def open_pdf(cls, path: str | Path) -> pymupdf.Document:
        source = cls.input_file(path)
        document = pymupdf.open(str(source))
        try:
            if not document.is_pdf:
                raise ValueError("El archivo no es un PDF válido.")
            if document.needs_pass:
                raise ValueError("El PDF requiere contraseña; no se admite lectura cifrada en esta versión.")
            if not 1 <= document.page_count <= cls.MAX_PAGES:
                raise ValueError("PDF vacío o superior a 1000 páginas.")
            return document
        except Exception:
            document.close()
            raise

    @staticmethod
    def page_indices(pages: list[int], total: int) -> list[int]:
        if not pages:
            raise ValueError("Indica al menos una página.")
        if len(set(pages)) != len(pages):
            raise ValueError("No se permiten páginas duplicadas.")
        if any(page < 1 or page > total for page in pages):
            raise ValueError(f"Las páginas deben estar entre 1 y {total}.")
        return [page - 1 for page in pages]

    @classmethod
    def document_bytes(cls, document: pymupdf.Document, **options) -> bytes:
        if not 1 <= document.page_count <= cls.MAX_PAGES:
            raise ValueError("El resultado debe tener entre 1 y 1000 páginas.")
        data = document.tobytes(**options)
        if not data or len(data) > cls.MAX_OUTPUT_BYTES:
            raise ValueError("La salida PDF supera el límite permitido.")
        return data

    @classmethod
    def write_outputs(cls, outputs: list[tuple[Path, bytes]]) -> None:
        """No sobrescribe archivos. Revierte archivos propios ante un fallo normal."""
        if not outputs:
            raise ValueError("No hay archivos para guardar.")
        if len(outputs) > 100:
            raise ValueError("Máximo 100 archivos por operación.")
        if sum(len(data) for _, data in outputs) > cls.MAX_OUTPUT_BYTES:
            raise ValueError("Las salidas superan 200 MiB en total.")
        paths = [cls.output_file(path, path.suffix.lower()) for path, _ in outputs]
        if len(set(paths)) != len(paths):
            raise ValueError("Hay rutas de salida duplicadas.")

        created: list[Path] = []
        try:
            for path, (_, data) in zip(paths, outputs):
                path.parent.mkdir(parents=True, exist_ok=True)
                with path.open("xb") as file:
                    created.append(path)
                    file.write(data)
                if path.stat().st_size != len(data):
                    raise IOError(f"Escritura incompleta: {path}")
        except Exception as error:
            failures = []
            for path in reversed(created):
                try:
                    path.unlink()
                except OSError:
                    failures.append(str(path))
            if failures:
                raise IOError(f"{error}. No se pudieron retirar: {failures}") from error
            raise

    @classmethod
    def save_pdf(cls, document: pymupdf.Document, output: Path, **options) -> None:
        data = cls.document_bytes(document, **options)
        with pymupdf.open(stream=data, filetype="pdf") as check:
            if not check.is_pdf or check.needs_pass or check.page_count != document.page_count:
                raise IOError("No se pudo verificar el PDF generado.")
        cls.write_outputs([(output, data)])

    @classmethod
    def text_document(cls, title: str, content: str) -> pymupdf.Document:
        """Compone texto plano paginado automáticamente, sin ejecutar HTML del usuario."""
        if not content.strip():
            raise ValueError("El contenido no puede estar vacío.")
        if len(content) + len(title) > cls.MAX_TEXT_CHARS:
            raise ValueError("El texto supera 100000 caracteres.")
        paragraphs = "".join(
            f"<p>{escape(line) if line.strip() else '&nbsp;'}</p>"
            for line in content.splitlines()
        )
        heading = f"<h1>{escape(title)}</h1>" if title.strip() else ""
        story = pymupdf.Story(
            html=heading + paragraphs,
            user_css=(
                "body {font-family: sans-serif; font-size: 11pt; color: #202630;}"
                "h1 {font-size: 22pt; color: #173c59; margin-bottom: 16pt;}"
                "p {margin: 0 0 5pt 0; overflow-wrap: anywhere;}"
            ),
        )
        page_rect = pymupdf.paper_rect("a4")
        content_rect = pymupdf.Rect(48, 48, page_rect.width - 48, page_rect.height - 48)
        with BytesIO() as buffer:
            writer = pymupdf.DocumentWriter(buffer)
            try:
                more = True
                count = 0
                while more:
                    count += 1
                    if count > 200:
                        raise ValueError("El texto supera el límite de 200 páginas generadas.")
                    device = writer.begin_page(page_rect)
                    more, _ = story.place(content_rect)
                    story.draw(device)
                    writer.end_page()
            finally:
                writer.close()
            data = buffer.getvalue()
        return pymupdf.open(stream=data, filetype="pdf")

    @staticmethod
    def report_error(operation: str, error: Exception) -> str:
        message = f"Error en {operation}: {error}"
        HelperPrint.print_error(message)
        return message
'''

        content = content.replace(
            "__PLURAL_NAME_SNAKE__",
            plural_name_snake,
        )

        # Crear el archivo
        HelperFile.write(
            folder_path=folder_path,
            file_name="helper_pdf.py",
            content=content,
        )
