import os
from helpers.helper_file import HelperFile


class PythonLangchainHttpGet:

    def invoke(self, full_path, plural_name_snake):
        """Genera el archivo http_get.py."""

        folder_path = os.path.join(full_path, plural_name_snake, "tools", "http")

        content = r'''import os
from urllib.parse import urlsplit

import httpx

from __PLURAL_NAME_SNAKE__.tools.tool import Tool
from __PLURAL_NAME_SNAKE__.tools.common.helper_document import HelperDocument


class HttpGet(Tool):

    NAME = "http_get"
    DESCRIPTION = "Consulta una API REST mediante GET, solo en orígenes previamente autorizados en HTTP_ALLOWED_ORIGINS. No sigue redirecciones ni acepta credenciales como argumentos. Devuelve estado y texto limitado."

    @staticmethod
    def origin(value: str) -> tuple[str, str, int]:
        parts = urlsplit(value)
        if parts.scheme not in {"http", "https"} or not parts.hostname or parts.username is not None or parts.password is not None:
            raise ValueError("URL HTTP(S) inválida o con credenciales.")
        return parts.scheme, parts.hostname.lower(), parts.port or (443 if parts.scheme == "https" else 80)

    def invoke(self, url: str, params: dict[str, str] | None = None) -> str:
        # Configuración explícita del operador; vacío = denegado.
        allowed = {self.origin(item.strip()) for item in os.getenv("HTTP_ALLOWED_ORIGINS", "").split(",") if item.strip()}
        parsed = httpx.URL(url)
        if self.origin(str(parsed)) not in allowed:
            raise PermissionError("Origen no autorizado en HTTP_ALLOWED_ORIGINS.")
        limit = 100000
        chunks = bytearray()
        truncated = False
        with httpx.Client(timeout=15.0, follow_redirects=False, trust_env=False) as client:
            with client.stream("GET", parsed, params=params) as response:
                for chunk in response.iter_bytes(chunk_size=8192):
                    remaining = limit - len(chunks)
                    chunks.extend(chunk[:remaining])
                    if len(chunk) > remaining:
                        truncated = True
                        break
                text = chunks.decode(response.encoding or "utf-8", errors="replace")
                return HelperDocument.result({"status_code": response.status_code, "success": response.is_success, "content_type": response.headers.get("content-type", ""), "body": text[:4000], "truncated": truncated or len(text)>4000})
'''

        content = content.replace(
            "__PLURAL_NAME_SNAKE__",
            plural_name_snake,
        )

        HelperFile.write(
            folder_path=folder_path,
            file_name="http_get.py",
            content=content,
        )
