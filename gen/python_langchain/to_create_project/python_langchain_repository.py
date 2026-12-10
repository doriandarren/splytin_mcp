import os
from helpers.helper_file import HelperFile


class PythonLangchainRepository:
    

    def invoke(self, full_path, plural_name_snake):
        
        # Init
        self.create_init(full_path, plural_name_snake)
        
        # Repository
        self.create_memory_repository(full_path, plural_name_snake)
        
        
        
    def create_init(
        self,
        full_path,
        plural_name_snake
    ):
        """
        Genera el archivo.
        """

        folder_path = os.path.join(full_path, plural_name_snake, "repositories")

        content = r''''''

        # Crear el archivo
        HelperFile.write(
            folder_path=folder_path,
            file_name="__init__.py",
            content=content
        )
        
        
    def create_memory_repository(self, full_path, plural_name_snake):
        """
        Genera el archivo.
        """

        folder_path = os.path.join(full_path, plural_name_snake, "repositories")

        content = f'''# {plural_name_snake}/config/settings.py
import json
import sqlite3

from pathlib import Path
from contextlib import closing

from langchain_core.messages import (
    BaseMessage,
    messages_to_dict,
    messages_from_dict,
)


class MemoryRepository:

    def __init__(
        self,
        database_path: Path,
        session_id: str = "default",
    ):

        self.database_path = Path(database_path)
        self.session_id = session_id

        # Crear directorio si no existe
        self.database_path.parent.mkdir(
            parents=True,
            exist_ok=True,
        )

        # Inicializar base de datos
        self.create_table()

    def connect(self) -> sqlite3.Connection:
        """
        Crea una conexión con SQLite.
        """

        return sqlite3.connect(
            str(self.database_path),
            timeout=30,
        )

    def create_table(self) -> None:
        """
        Crea la tabla de conversaciones.
        """

        with closing(self.connect()) as connection:

            with connection:

                connection.execute("""
                    CREATE TABLE IF NOT EXISTS conversations (
                        id INTEGER PRIMARY KEY AUTOINCREMENT,
                        session_id TEXT NOT NULL,
                        messages TEXT NOT NULL,
                        message_count INTEGER NOT NULL,
                        created_at DATETIME
                            DEFAULT CURRENT_TIMESTAMP
                    )
                """)

                connection.execute("""
                    CREATE INDEX IF NOT EXISTS
                        idx_conversations_session
                    ON conversations (session_id, id)
                """)

    def save(self, messages: list[BaseMessage]) -> None:
        """
        Guarda un intercambio completo de conversación.
        """

        if not messages:
            return

        data = json.dumps(
            messages_to_dict(messages),
            ensure_ascii=False,
        )

        with closing(self.connect()) as connection:

            with connection:

                connection.execute("""
                    INSERT INTO conversations (
                        session_id,
                        messages,
                        message_count
                    )
                    VALUES (?, ?, ?)
                """, (
                    self.session_id,
                    data,
                    len(messages),
                ))

    def load(
        self,
        max_messages: int = 50,
    ) -> list[BaseMessage]:
        """
        Recupera los últimos intercambios completos.

        No elimina las conversaciones antiguas
        de la base de datos.
        """

        if max_messages <= 0:
            return []

        exchanges = []
        total_messages = 0

        with closing(self.connect()) as connection:

            cursor = connection.execute("""
                SELECT messages, message_count
                FROM conversations
                WHERE session_id = ?
                ORDER BY id DESC
            """, (self.session_id,))

            for data, message_count in cursor:

                # No dividir intercambios completos
                if (
                    exchanges
                    and total_messages + message_count > max_messages
                ):
                    break

                messages = messages_from_dict(
                    json.loads(data)
                )

                exchanges.append(messages)

                total_messages += message_count

                if total_messages >= max_messages:
                    break

        history = []

        # Restaurar orden cronológico
        for exchange in reversed(exchanges):
            history.extend(exchange)

        return history

    def clear(self) -> None:
        """
        Elimina el historial de la sesión actual.
        """

        with closing(self.connect()) as connection:

            with connection:

                connection.execute("""
                    DELETE FROM conversations
                    WHERE session_id = ?
                """, (self.session_id,))

    def count(self) -> int:
        """
        Devuelve el número de mensajes almacenados
        en la sesión actual.
        """

        with closing(self.connect()) as connection:

            cursor = connection.execute("""
                SELECT COALESCE(SUM(message_count), 0)
                FROM conversations
                WHERE session_id = ?
            """, (self.session_id,))

            return int(cursor.fetchone()[0])

'''

        # Crear el archivo
        HelperFile.write(
            folder_path=folder_path,
            file_name="memory_repository.py",
            content=content
        )