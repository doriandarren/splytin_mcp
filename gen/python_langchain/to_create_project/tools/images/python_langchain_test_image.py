import os
import shutil

from helpers.helper_print import HelperPrint


class PythonLangchainTestImage:

    def invoke(self, full_path, plural_name_snake):
        """
        Copia la imagen de ejemplo al storage del proyecto.
        """

        resources_path = (
            "/Users/dorian/PythonProjects/splytin_mcp/resources"
        )

        image_source = os.path.join(
            resources_path,
            "images",
            "test_image.png"
        )

        image_folder = os.path.join(
            full_path,
            plural_name_snake,
            "storage",
            "images"
        )

        # Crear directorio
        os.makedirs(image_folder, exist_ok=True)

        # Copiar archivo
        shutil.copy2(image_source, image_folder)

        HelperPrint.print_green(
            "Imagen de ejemplo copiada correctamente."
        )