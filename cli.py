import sys
import os

from gen.python_langchain.main_python_langchain import MainPythonLangchain
from gen.react_ts.main_react_ts import MainReactTs

BASE_DIR = os.path.abspath(os.path.join(os.path.dirname(__file__), ".."))
if BASE_DIR not in sys.path:
    sys.path.insert(0, BASE_DIR)

from helpers.helper_menu import HelperMenu
from helpers.helper_print import HelperPrint
from gen.export_diagrams.main_export_diagrams import MainExportDiagrams
from gen.import_diagrams.main_import_diagrams import main_import_diagrams
from gen.react.main_react import main_react

from gen.php_laravel.main_laravel import main_laravel
from gen.python_django.main_python_django import main_python_django
from gen.databases.main_database import MainDatabase
from gen.kotlin.main_kotlin import main_kotlin
from gen.blender.main_blender import main_blender


def start():
    
    HelperPrint.print_header("Bienvenido al Sistema")

    while True:
        opt = HelperMenu.menu_list("Lenguajes", [
            {"name": "Blender", "value": "blender"},
            {"name": "Database", "value": "database"},
            {"name": "Import Diagrams", "value": "import_diagrams"},
            {"name": "Export Diagrams", "value": "export_diagrams"},
            {"name": "Laravel", "value": "laravel"},
            {"name": "React", "value": "react"},
            {"name": "React TS", "value": "react_ts"},
            {"name": "Python Django", "value": "python_django"},
            {"name": "Python Langchain", "value": "python_langchain"},
            {"name": "Kotlin", "value": "kotlin"},
            {"name": "Salir", "value": "salir"},
        ])

        match opt:
            case "database":
                obj = MainDatabase()
                obj.invoke()
            case "export_diagrams":
                obj = MainExportDiagrams()
                obj.invoke()
            case "import_diagrams":
                main_import_diagrams()
            case "laravel":
                main_laravel()
            case "react":
                main_react()
            case "react_ts":
                obj = MainReactTs()
                obj.invoke()
            case "python_langchain":
                obj = MainPythonLangchain()
                obj.invoke()
            case "python_django":
                main_python_django()
            case "kotlin":
                main_kotlin()
            case "blender":
                full_path = os.path.dirname(__file__)
                main_blender(full_path)
            case "salir" | None:
                break
            case _:
                # por seguridad si llega algo raro
                pass

    print("\nBye...")




if __name__ == "__main__":    
    start()
