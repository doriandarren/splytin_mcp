import os
import shutil

from helpers.helper_print import HelperPrint


class PythonLangchainTestPdf:

    def invoke(self, full_path, plural_name_snake):
        """
        Copia el PDF de ejemplo al storage del proyecto.
        """

        resources_path = (
            "/Users/dorian/PythonProjects/splytin_mcp/resources"
        )

        pdf_source = os.path.join(
            resources_path,
            "pdf",
            "test_contrato_arrendamiento.pdf"
        )

        pdf_folder = os.path.join(
            full_path,
            plural_name_snake,
            "storage",
            "pdf"
        )

        # Crear directorio
        os.makedirs(pdf_folder, exist_ok=True)

        # Copiar archivo
        shutil.copy2(pdf_source, pdf_folder)

        HelperPrint.print_green(
            "Archivo PDF de ejemplo copiado correctamente."
        )