from helpers.helper_print import print_green, run_command


class LaravelSpatie:

    def invoke(self, full_path):
        self.install(full_path)
        self.publish(full_path)
    
    
    def install(self, full_path):
        # Instalar dependencias
        run_command(
            "composer require spatie/laravel-activitylog",
            cwd=full_path
        )
        print_green("spatie/laravel-activitylog instalado.")
    
    
    
    def publish(self, full_path):
        # Instalar dependencias
        run_command(
            'php artisan vendor:publish --tag="activitylog-migrations"',
            cwd=full_path
        )
        print_green("spatie/laravel-activitylog instalado.")
    
    
    
    
   