import os
import json

from gen.python_django.to_create_project.postman.helpers.helper_dj_postman import HelperDjPostman
from helpers.helper_file import HelperFile
from helpers.helper_print import dd


class LaravelPostman:

    def invoke(self, full_path, project_name, domain_name, password):
        """
        Genera la colección Postman del proyecto Laravel.
        """

        folder_path = os.path.join(full_path, "public", "SCRIPTS")


        collection = HelperDjPostman.build_collection(
            project_name=project_name,
            domain_name=domain_name,
            password=password
        )


        content = json.dumps(
            collection,
            ensure_ascii=False,
            indent=2
        )

        # Crear el archivo
        HelperFile.write(
            folder_path=folder_path,
            file_name=f"API-{project_name}.postman.collection.json",
            content=content
        )