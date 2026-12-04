import pymysql

from pathlib import Path
from rich.text import Text

from helpers.helper_print import HelperPrint
from helpers.helper_menu import HelperMenu
from helpers.helper_string import HelperString

from gen.databases.helpers.helper_connection import HelperConnection
from gen.export_diagrams.main_export_diagrams import (
    create_export_diagrams_by_list
)


class HelperDatabase:

    SYSTEM_DATABASES = {
        "information_schema",
        "performance_schema",
        "mysql",
        "sys",
    }

    EXCLUDED_COLUMNS = {
        "id",
        "created_at",
        "updated_at",
        "deleted_at",
    }

    @staticmethod
    def select_database(
        host,
        user,
        password,
        port=3306,
        exclude_system=True
    ):
        """Muestra un menú de selección de bases de datos."""

        try:

            with HelperConnection.get_connection(
                host=host,
                user=user,
                password=password,
                port=port
            ) as connection:

                databases = HelperConnection.get_databases(connection)

            if exclude_system:

                databases = [
                    database
                    for database in databases
                    if database not in HelperDatabase.SYSTEM_DATABASES
                ]

            if not databases:

                HelperPrint.print_red(
                    "❌ No hay bases de datos disponibles."
                )

                return None

            options = [
                {
                    "name": database,
                    "value": database
                }
                for database in databases
            ]

            options.append({
                "name": "Volver",
                "value": None
            })

            return HelperMenu.menu_list(
                "Selecciona una base de datos:",
                options
            )

        except pymysql.MySQLError as err:

            HelperPrint.print_red(
                f"❌ Error de conexión: {err}"
            )

            return None

    @staticmethod
    def filter_tables(tables, input_tables=None):
        """Filtra las tablas seleccionadas por el usuario."""

        if not input_tables:
            return tables

        selected_tables = set(input_tables)

        return [
            table
            for table in tables
            if table in selected_tables
        ]

    @staticmethod
    def filter_columns(
        columns,
        foreign_keys,
        excluded_columns=None
    ):
        """Filtra y formatea las columnas de una tabla."""

        if excluded_columns is None:
            excluded_columns = HelperDatabase.EXCLUDED_COLUMNS

        fk_columns = {
            fk["column"]
            for fk in foreign_keys
        }

        filtered_columns = []

        for column in columns:

            column_name = column["Field"]
            column_type = column["Type"]

            if column_name in excluded_columns:
                continue

            if column_name in fk_columns:

                filtered_columns.append(
                    f"{column_name}:fk"
                )

            else:

                filtered_columns.append(
                    f"{column_name}:{column_type}"
                )

        return filtered_columns

    @staticmethod
    def print_table(table_name, columns):
        """Muestra la información de una tabla mediante Rich."""

        table_format = HelperString.convert_word(table_name)

        content = Text()

        content.append(
            f"[{table_name}] ",
            style="bold cyan"
        )

        content.append(
            table_format["singular"],
            style="green"
        )

        content.append(" *** ", style="dim")

        content.append(
            table_format["plural"],
            style="green"
        )

        content.append(" : ")

        content.append(" ".join(columns))

        HelperPrint.console.print(content)
        HelperPrint.console.print()

    @staticmethod
    def export_diagrams(list_tables, database, assets_dir=None):
        """Exporta los diagramas de las tablas."""

        if assets_dir is None:

            assets_dir = (
                Path(__file__).resolve().parents[1]
                / "assets"
            )

        create_export_diagrams_by_list(
            list_tables,
            database,
            str(assets_dir)
        )