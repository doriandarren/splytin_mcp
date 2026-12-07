import os
import xml.etree.ElementTree as ET

from helpers.helper_print import HelperPrint


class MainExportDiagrams:

    def invoke(self):

        HelperPrint.print_header("EXPORT DIAGRAMS")

        while True:

            table = input(
                "🔤 Nombre de la tabla: "
            ).strip()

            columns_input = input(
                "✏️ Escribe los campos separados por espacios "
                "(sin incluir id, timestamps): "
            ).strip()

            user_columns = columns_input.split()

            if not table or not user_columns:

                print("❌ Datos inválidos. Inténtalo de nuevo.")

            else:

                self.create_export_diagrams(
                    table,
                    user_columns
                )

            continuar = input(
                "¿Deseas agregar otra tabla? (s/n): "
            ).strip().lower()

            if continuar != "s":
                break



    # ==========================================================
    # CREATE DIAGRAM
    # ==========================================================

    def create_export_diagrams(self, table, user_columns):

        list_tables = [
            {
                "table_name": table,
                "columns": user_columns,
                "foreign_keys": []
            }
        ]

        self.create_export_diagrams_by_list(
            list_tables,
            f"{table}_diagram_generated",
            os.getcwd()
        )




    # ==========================================================
    # CREATE DIAGRAM BY LIST
    # ==========================================================

    def create_export_diagrams_by_list(
        self,
        list_tables,
        database="database_diagram_generated",
        assets_dir_param=None
    ):

        parent_id = "WIyWlLk6GJQsqaUBKTNV-1"

        mxfile = ET.Element("mxfile", {
            "host": "app.diagrams.net",
            "agent": "PythonGenerated",
            "version": "26.1.3"
        })

        diagram = ET.SubElement(mxfile, "diagram", {
            "id": "all-tables-diagram-id",
            "name": "Page-1"
        })

        graph_model = ET.SubElement(diagram, "mxGraphModel", {
            "dx": "1434",
            "dy": "785",
            "grid": "1",
            "gridSize": "10",
            "guides": "1",
            "tooltips": "1",
            "connect": "1",
            "arrows": "1",
            "fold": "1",
            "page": "1",
            "pageScale": "1",
            "pageWidth": "827",
            "pageHeight": "1169",
            "math": "0",
            "shadow": "0"
        })

        root = ET.SubElement(graph_model, "root")

        ET.SubElement(root, "mxCell", {
            "id": "WIyWlLk6GJQsqaUBKTNV-0"
        })

        ET.SubElement(root, "mxCell", {
            "id": parent_id,
            "parent": "WIyWlLk6GJQsqaUBKTNV-0"
        })

        # Configuración del diseño

        x = 40
        y = 40

        table_width = 240
        column_height = 26

        margin_x = 200
        margin_y = 150

        max_height_in_column = 6000

        # Registro de identificadores de columnas

        column_ids = {}

        # ======================================================
        # PHASE 1: CREATE TABLES AND COLUMNS
        # ======================================================

        for item in list_tables:

            table_name = item["table_name"]
            user_columns = item["columns"]

            columns = self.prepare_columns(user_columns)

            table_id = f"{table_name}-0"

            table_height = (
                30 + column_height * len(columns)
            )

            if (
                y > 40
                and y + table_height > max_height_in_column
            ):

                x += table_width + margin_x
                y = 40

            table_cell = ET.SubElement(root, "mxCell", {
                "id": table_id,
                "value": table_name,
                "style": (
                    "swimlane;fontStyle=2;"
                    "align=center;verticalAlign=top;"
                    "childLayout=stackLayout;"
                    "horizontal=1;startSize=26;"
                    "horizontalStack=0;resizeParent=1;"
                    "resizeLast=0;collapsible=1;"
                    "marginBottom=0;rounded=0;"
                    "shadow=0;strokeWidth=1;"
                ),
                "parent": parent_id,
                "vertex": "1"
            })

            geometry = ET.SubElement(
                table_cell,
                "mxGeometry",
                {
                    "x": str(x),
                    "y": str(y),
                    "width": str(table_width),
                    "height": str(table_height),
                    "as": "geometry"
                }
            )

            ET.SubElement(geometry, "mxRectangle", {
                "x": str(x + 10),
                "y": str(y + 20),
                "width": str(table_width),
                "height": "26",
                "as": "alternateBounds"
            })

            # Crear columnas

            for i, field in enumerate(columns):

                column_name = self.get_column_name(field)

                column_id = f"{table_id}-{i + 1}"

                # Registrar identificador de la columna

                column_ids[
                    (table_name, column_name)
                ] = column_id

                cell = ET.SubElement(root, "mxCell", {
                    "id": column_id,
                    "value": field,
                    "style": (
                        "text;align=left;"
                        "verticalAlign=top;"
                        "spacingLeft=4;spacingRight=4;"
                        "overflow=hidden;rotatable=0;"
                        "points=[[0,0.5],[1,0.5]];"
                        "portConstraint=eastwest;"
                    ),
                    "parent": table_id,
                    "vertex": "1"
                })

                ET.SubElement(cell, "mxGeometry", {
                    "y": str(column_height * (i + 1)),
                    "width": str(table_width),
                    "height": str(column_height),
                    "as": "geometry"
                })

            y += table_height + margin_y

        # ======================================================
        # PHASE 2: CREATE FOREIGN KEY RELATIONS
        # ======================================================

        total_relations = self.create_foreign_key_relations(
            root,
            parent_id,
            list_tables,
            column_ids
        )

        # ======================================================
        # SAVE DIAGRAM
        # ======================================================

        filename = str(database)

        if not filename.lower().endswith(".drawio"):
            filename += ".drawio"

        if assets_dir_param:

            assets_dir = assets_dir_param

        else:

            base_dir = os.path.dirname(
                os.path.abspath(__file__)
            )

            assets_dir = os.path.join(
                base_dir,
                "assets"
            )

        os.makedirs(assets_dir, exist_ok=True)

        output_filename = os.path.join(
            assets_dir,
            filename
        )

        ET.ElementTree(mxfile).write(
            output_filename,
            encoding="utf-8",
            xml_declaration=True
        )

        HelperPrint.print_green(
            f"✅ Diagrama generado en {output_filename}"
        )

        print(f"📋 Total tablas: {len(list_tables)}")
        print(f"🔗 Total relaciones FK: {total_relations}")



    # ==========================================================
    # PREPARE COLUMNS
    # ==========================================================

    def prepare_columns(self, user_columns):
        """Prepara las columnas evitando duplicados."""

        columns = []

        existing_columns = set()

        all_columns = (
            ["id"]
            + list(user_columns)
            + ["created_at", "updated_at", "deleted_at"]
        )

        for field in all_columns:

            column_name = self.get_column_name(field)

            if column_name in existing_columns:
                continue

            existing_columns.add(column_name)

            columns.append(field)

        return columns

    # ==========================================================
    # GET COLUMN NAME
    # ==========================================================

    def get_column_name(self, field):
        """Obtiene el nombre de una columna sin su tipo."""

        return str(field).split(":", 1)[0].strip()

    # ==========================================================
    # CREATE FOREIGN KEY RELATIONS
    # ==========================================================

    def create_foreign_key_relations(
        self,
        root,
        parent_id,
        list_tables,
        column_ids
    ):
        """Genera las relaciones entre las tablas."""

        total_relations = 0

        created_relations = set()

        for item in list_tables:

            table_name = item["table_name"]

            foreign_keys = item.get("foreign_keys") or []

            relations = self.normalize_foreign_keys(
                foreign_keys
            )

            for foreign_key in relations:

                column_name = foreign_key["column_name"]

                referenced_table = foreign_key[
                    "referenced_table"
                ]

                referenced_column = foreign_key[
                    "referenced_column"
                ]

                source_id = column_ids.get(
                    (table_name, column_name)
                )

                target_id = column_ids.get(
                    (referenced_table, referenced_column)
                )

                # Comprobar que existen ambos extremos

                if not source_id or not target_id:

                    print(
                        f"⚠️ Relación omitida: "
                        f"{table_name}.{column_name} -> "
                        f"{referenced_table}.{referenced_column}"
                    )

                    continue

                relation_key = (
                    source_id,
                    target_id
                )

                # Evitar relaciones duplicadas

                if relation_key in created_relations:
                    continue

                created_relations.add(relation_key)

                total_relations += 1

                self.create_foreign_key_edge(
                    root=root,
                    parent_id=parent_id,
                    edge_id=f"foreign-key-{total_relations}",
                    source_id=source_id,
                    target_id=target_id
                )

        return total_relations

    # ==========================================================
    # CREATE FOREIGN KEY EDGE
    # ==========================================================
    def create_foreign_key_edge(
        self,
        root,
        parent_id,
        edge_id,
        source_id,
        target_id
    ):
        """Crea un conector ortogonal entre dos columnas."""

        edge = ET.SubElement(root, "mxCell", {
            "id": edge_id,
            "value": "",
            "style": (
                "edgeStyle=orthogonalEdgeStyle;"
                "libavoidRouting=1;"
                "orthogonalLoop=1;"
                "jettySize=auto;"
                "html=1;"
                "rounded=1;"
                "startArrow=ERmany;"
                "startFill=0;"
                "endArrow=ERone;"
                "endFill=0;"
                "strokeWidth=1;"
                "jumpStyle=arc;"
                "jumpSize=8;"
            ),
            "edge": "1",
            "parent": parent_id,
            "source": source_id,
            "target": target_id
        })

        ET.SubElement(edge, "mxGeometry", {
            "relative": "1",
            "as": "geometry"
        })

  
    # ==========================================================
    # NORMALIZE FOREIGN KEYS
    # ==========================================================

    def normalize_foreign_keys(self, foreign_keys):
        """Normaliza diferentes formatos de claves foráneas."""

        relations = []

        if isinstance(foreign_keys, dict):

            # Formato: una única FK como diccionario

            keys = {
                str(key).lower()
                for key in foreign_keys
            }

            if "column_name" in keys or "column" in keys:

                foreign_keys = [foreign_keys]

            else:

                # Formato: diccionario indexado por columna

                normalized = []

                for column_name, reference in foreign_keys.items():

                    if isinstance(reference, dict):

                        normalized.append({
                            **reference,
                            "column_name": column_name
                        })

                    elif isinstance(reference, str):

                        referenced_table, separator, referenced_column = (
                            reference.partition(".")
                        )

                        normalized.append({
                            "column_name": column_name,
                            "referenced_table": referenced_table,
                            "referenced_column": (
                                referenced_column if separator else "id"
                            )
                        })

                    elif isinstance(reference, (list, tuple)):

                        if len(reference) == 2:

                            normalized.append({
                                "column_name": column_name,
                                "referenced_table": reference[0],
                                "referenced_column": reference[1]
                            })

                        else:

                            print(
                                f"⚠️ FK no reconocida: "
                                f"{column_name}: {reference}"
                            )

                    else:

                        print(
                            f"⚠️ FK no reconocida: "
                            f"{column_name}: {reference}"
                        )

                foreign_keys = normalized

        if not isinstance(foreign_keys, (list, tuple)):

            print("⚠️ Formato de claves foráneas no reconocido.")

            return relations

        for foreign_key in foreign_keys:

            if isinstance(foreign_key, dict):

                data = {
                    str(key).lower(): value
                    for key, value in foreign_key.items()
                }

                column_name = (
                    data.get("column_name")
                    or data.get("column")
                )

                referenced_table = (
                    data.get("referenced_table_name")
                    or data.get("referenced_table")
                    or data.get("reference_table")
                    or data.get("table")
                )

                referenced_column = (
                    data.get("referenced_column_name")
                    or data.get("referenced_column")
                    or data.get("reference_column")
                )

            elif (
                isinstance(foreign_key, (list, tuple))
                and len(foreign_key) == 3
            ):

                (
                    column_name,
                    referenced_table,
                    referenced_column
                ) = foreign_key

            else:

                print(f"⚠️ FK no reconocida: {foreign_key}")

                continue

            if not all([
                column_name,
                referenced_table,
                referenced_column
            ]):

                print(f"⚠️ FK incompleta: {foreign_key}")

                continue

            relations.append({
                "column_name": str(column_name).strip(),
                "referenced_table": str(referenced_table).strip(),
                "referenced_column": str(referenced_column).strip()
            })

        return relations
    
    