import os
from helpers.helper_file import HelperFile


class PythonLangchainMain:
    
    def invoke(self, full_path, main_app):
        self.create_init(full_path)
        self.create_cli(full_path, main_app)
        self.create_start(full_path, main_app)
        self.create_todo_md(full_path, main_app)
    



    def create_init(self, full_path):
        """
        Genera el archivo.
        """

        folder_path = os.path.join(full_path, "main")

        content = r''''''

        # Crear el archivo
        HelperFile.write(
            folder_path=folder_path,
            file_name="__init__.py",
            content=content
        )
        
        
    
    
    def create_cli(self, full_path, main_app):
        """
        Genera el archivo.
        """

        folder_path = os.path.join(full_path, "main")

        content = f'''from {main_app}.document_start import DocumentStart

class Cli:

    def invoke(self):
        """
        Genera el archivo.
        """
        obj = DocumentStart()
        obj.invoke()





if __name__ == '__main__':
    obj = Cli()
    obj.invoke()
        '''

        # Crear el archivo
        HelperFile.write(
            folder_path=folder_path,
            file_name="__init__.py",
            content=content
        )
        
    
        
    def create_start(self, full_path, main_app):
        """
        Genera el archivo.
        """

        folder_path = os.path.join(full_path, "main")

        content = r''''''

        # Crear el archivo
        HelperFile.write(
            folder_path=folder_path,
            file_name="__init__.py",
            content=content
        )
        
    
        
    def create_todo_md(self, full_path, main_app):
        """
        Genera el archivo.
        """

        folder_path = os.path.join(full_path, "main")

        content = r''''''

        # Crear el archivo
        HelperFile.write(
            folder_path=folder_path,
            file_name="__init__.py",
            content=content
        )