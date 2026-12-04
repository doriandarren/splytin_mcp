import pymysql
from pymysql.cursors import DictCursor


class HelperConnection:

    @staticmethod
    def get_connection(
        host,
        user,
        password,
        database=None,
        port=3306
    ):
        """Establece una conexión con MySQL o MariaDB."""

        return pymysql.connect(
            host=host,
            port=port,
            user=user,
            password=password,
            database=database,
            charset="utf8mb4",
            cursorclass=DictCursor,
        )

    @staticmethod
    def get_databases(connection):
        """Obtiene las bases de datos disponibles."""

        with connection.cursor() as cursor:

            cursor.execute("SHOW DATABASES")

            return sorted(
                row["Database"]
                for row in cursor.fetchall()
            )

    @staticmethod
    def get_tables(connection):
        """Obtiene las tablas de una base de datos."""

        with connection.cursor() as cursor:

            cursor.execute("SHOW TABLES")

            return sorted(
                next(iter(table.values()))
                for table in cursor.fetchall()
            )

    @staticmethod
    def get_columns(connection, table_name):
        """Obtiene las columnas de una tabla."""

        table_name = table_name.replace("`", "``")

        with connection.cursor() as cursor:

            cursor.execute(f"DESCRIBE `{table_name}`")

            return cursor.fetchall()

    @staticmethod
    def get_foreign_keys(connection, database, table_name):
        """Obtiene las claves foráneas de una tabla."""

        query = """
            SELECT
                kcu.COLUMN_NAME AS `column`,
                kcu.REFERENCED_TABLE_NAME AS referenced_table,
                kcu.REFERENCED_COLUMN_NAME AS referenced_column,
                kcu.CONSTRAINT_NAME AS constraint_name
            FROM information_schema.KEY_COLUMN_USAGE kcu
            WHERE kcu.TABLE_SCHEMA = %s
            AND kcu.TABLE_NAME = %s
            AND kcu.REFERENCED_TABLE_NAME IS NOT NULL
            ORDER BY
                kcu.CONSTRAINT_NAME,
                kcu.ORDINAL_POSITION
        """

        with connection.cursor() as cursor:

            cursor.execute(query, (database, table_name))

            return cursor.fetchall()

    @staticmethod
    def get_table_structure(connection, database, table_name):
        """Obtiene las columnas y relaciones de una tabla."""

        return {
            "table_name": table_name,
            "columns": HelperConnection.get_columns(
                connection,
                table_name
            ),
            "foreign_keys": HelperConnection.get_foreign_keys(
                connection,
                database,
                table_name
            ),
        }