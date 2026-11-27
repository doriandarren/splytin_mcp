import os
from helpers.helper_print import HelperPrint


class PythonLangchainStorage:

    def invoke(self, full_path):
        """
        Genera el archivo.
        """
        
        storage_path = os.path.join(full_path, "storage")

        os.makedirs(storage_path, exist_ok=True)

        HelperPrint.print_green("Carpeta storage creada")