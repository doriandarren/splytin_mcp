import os
from helpers.helper_file import HelperFile


class PythonLangchainHelperDocument:

    def invoke(self, full_path, plural_name_snake):
        """Genera el archivo helper_document.py."""

        folder_path = os.path.join(full_path, plural_name_snake, "tools", "common")

        content = r'''import json
from io import BytesIO
from pathlib import Path
from zipfile import ZipFile


class HelperDocument:
    """Validaciones de documentos; no es una herramienta de LangChain."""

    MAX_BYTES = 25 * 1024 * 1024
    MAX_EXPANDED_BYTES = 100 * 1024 * 1024
    MAX_MEMBERS = 5000
    MAX_RESULT = 10000

    @classmethod
    def input_file(cls, path: Path, suffix: str) -> Path:
        if path.suffix.lower() != suffix:
            raise ValueError(f"Se requiere un archivo {suffix}.")
        if not path.is_file():
            raise FileNotFoundError(str(path))
        if not 0 < path.stat().st_size <= cls.MAX_BYTES:
            raise ValueError("Archivo vacío o superior a 25 MiB.")
        if suffix in {".docx", ".xlsx", ".pptx", ".zip"}:
            with ZipFile(path) as archive:
                members = archive.infolist()
                if len(members) > cls.MAX_MEMBERS or sum(m.file_size for m in members) > cls.MAX_EXPANDED_BYTES:
                    raise ValueError("Archivo comprimido supera los límites permitidos.")
        return path

    @classmethod
    def save_bytes(cls, path: Path, data: bytes, suffix: str) -> str:
        if path.suffix.lower() != suffix:
            raise ValueError(f"Se requiere una salida {suffix}.")
        if len(data) > cls.MAX_BYTES:
            raise ValueError("Salida superior a 25 MiB.")
        path.parent.mkdir(parents=True, exist_ok=True)
        # Modo exclusivo: nunca sobrescribir el original ni otra salida.
        with path.open("xb") as stream:
            try:
                stream.write(data)
            except BaseException:
                stream.close()
                path.unlink(missing_ok=True)
                raise
        return cls.result({"success": True, "path": str(path), "bytes_written": len(data)})

    @classmethod
    def save_office(cls, document, path: Path, suffix: str) -> str:
        with BytesIO() as buffer:
            document.save(buffer)
            return cls.save_bytes(path, buffer.getvalue(), suffix)

    @classmethod
    def result(cls, data) -> str:
        text = json.dumps(data, ensure_ascii=False, default=str)
        if len(text) > cls.MAX_RESULT:
            raise ValueError("Resultado demasiado largo; solicita un intervalo menor.")
        return text

    @classmethod
    def text_chunk(cls, text: str, offset: int = 0, limit: int = 6000) -> str:
        if not 0 <= offset <= len(text) or not 1 <= limit <= 6000:
            raise ValueError("Offset o límite inválido (máximo 6000 caracteres).")
        end = min(offset + limit, len(text))
        # JSON escaping can increase the length; shrink while necessary.
        while True:
            data = {"text": text[offset:end], "total_chars": len(text), "next_offset": end if end < len(text) else None}
            try:
                return cls.result(data)
            except ValueError:
                if end <= offset + 1:
                    raise
                end = offset + (end - offset) // 2
'''

        content = content.replace(
            "__PLURAL_NAME_SNAKE__",
            plural_name_snake,
        )

        HelperFile.write(
            folder_path=folder_path,
            file_name="helper_document.py",
            content=content,
        )
