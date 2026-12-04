import pymysql

from helpers.helper_menu import HelperMenu
from helpers.helper_print import HelperPrint

from gen.databases.helpers.helper_connection import HelperConnection
from gen.databases.helpers.helper_database import HelperDatabase


class DatabaseListTables:

    def invoke(
        self,
        host,
        user,
        password,
        port=3306
    ):
        """Lista las tablas de una base de datos."""

        try:

            # Seleccionar base de datos
            database = HelperDatabase.select_database(
                host=host,
                user=user,
                password=password,
                port=port
            )

            if database is None:
                return

            # Seleccionar tablas
            input_tables = input(
                "Nombre tablas [Separadas por espacios | Todas por defecto]: "
            ).split()

            HelperPrint.print_header(
                f"Database: {database}",
                icon="🗄️"
            )

            list_tables = []

            with HelperConnection.get_connection(
                host=host,
                user=user,
                password=password,
                database=database,
                port=port
            ) as connection:

                tables = HelperConnection.get_tables(connection)

                tables = HelperDatabase.filter_tables(
                    tables,
                    input_tables
                )

                if not tables:

                    HelperPrint.print_red(
                        "❌ No se encontraron las tablas especificadas."
                    )

                    return

                for table_name in tables:

                    structure = HelperConnection.get_table_structure(
                        connection,
                        database,
                        table_name
                    )

                    foreign_keys = structure["foreign_keys"]

                    filtered_columns = HelperDatabase.filter_columns(
                        structure["columns"],
                        foreign_keys
                    )

                    list_tables.append({
                        "table_name": table_name,
                        "columns": filtered_columns,
                        "foreign_keys": foreign_keys,
                    })

                    HelperDatabase.print_table(
                        table_name,
                        filtered_columns
                    )

            HelperDatabase.export_diagrams(
                list_tables,
                database
            )

            HelperPrint.print_green(
                "\n✅ Tablas y diagramas generados correctamente.\n"
            )

        except pymysql.MySQLError as err:

            HelperPrint.print_red(
                f"❌ Error de base de datos: {err}"
            )

        except Exception as err:

            HelperPrint.print_red(
                f"❌ Error: {err}"
            )
            
        HelperMenu.pause()
    