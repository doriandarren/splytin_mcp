from __future__ import annotations

from typing import Any

import os
from dotenv import load_dotenv
from gen.php_laravel.to_create_project.auth.laravel_module_auth import LaravelModuleAuth
from gen.php_laravel.to_create_project.laravel_spatie import LaravelSpatie
from gen.php_laravel.to_create_project.modules.laravel_module_dev import LaravelModuleDev
from gen.php_laravel.to_create_project.modules.laravel_module_dashboard import LaravelModuleDashboard
from gen.php_laravel.to_create_project.scripts.postman.laravel_postman import LaravelPostman
from gen.php_laravel.to_create_project.shared.laravel_shared import LaravelShared
from gen.php_laravel.to_create_project.updates.laravel_update_route_api_php import LaravelUpdateRouteApiPhp
from gen.php_laravel.to_create_project.utilities.laravel_utilities import LaravelUtilities
from gen.python_django.to_create_project.postman.dj_postman import DjPostman
from helpers.helper_columns import HelperColumns
from gen.php_laravel.to_create_project.laravel_batch_processes import LaravelBatchProcesses
from gen.php_laravel.to_create_project.laravel_enums import LaravelEnums
from gen.php_laravel.to_create_project.laravel_maatwebsite_excel import LaravelMaatwebsiteExcel
from gen.php_laravel.to_create_project.laravel_fpdf_merge import LaravelFpdfMerge
from gen.php_laravel.to_create_project.laravel_by_command_line import LaravelByCommandLine
from gen.php_laravel.to_create_project.laravel_snappy import LaravelSnappy
from gen.php_laravel.to_create_project.modules.laravel_module_fake_data import LaravelModuleFakeData
from gen.php_laravel.to_create_project.generate_api_controller import generate_api_controller
from gen.php_laravel.to_create_project.laravel_default_role_permissions import LaravelDefaultRolePermissions
from gen.php_laravel.to_create_project.generate_query_filter import generate_query_filter
from gen.php_laravel.to_create_project.generate_test_email import generate_test_mail
from gen.php_laravel.to_create_project.requests.generate_base_api_request import generate_base_api_request
from gen.php_laravel.to_create_project.traits.laravel_trait_api_response import LaravelTraitApiResponse
from gen.php_laravel.to_create_project.traits.laravel_trait_tracks_users import LaravelTraitTracksUsers
from gen.php_laravel.to_create_project.updates.update_ability_user_model import update_ability_user_model
from gen.php_laravel.to_create_project.updates.update_app_service_provider import update_app_service_provider
from gen.php_laravel.to_create_project.updates.update_role_user_model import update_role_user_model
from gen.python_django.helpers.helper_dj_domain import HelperDjDomain
from gen.python_django.to_create_module_crud.standard_module_crud_python_django import StandardModuleCrudPythonDjango
from gen.python_django.to_create_project.core.dj_api_response import DjApiResponse
from gen.python_django.to_create_project.core.dj_core_models import DjCoreModels
from gen.python_django.to_create_project.core.dj_message_channel import DjMessageChannel
from gen.python_django.to_create_project.core.dj_http import DjHttp
from gen.python_django.to_create_project.core.dj_file_helpers import DjFileHelpers
from gen.python_django.to_create_project.core.dj_core_file_init import DjCoreFileInit
from gen.python_django.to_create_project.core.dj_custom_logging import DjCustomLogging
from gen.python_django.to_create_project.dj_cors import DjCors
from gen.python_django.to_create_project.dj_celery import DjCelery
from gen.python_django.to_create_project.dj_faker import DjFaker
from gen.python_django.to_create_project.dj_gunicorn_and_whitenoise import DjGunicornAndWhitenoise
from gen.python_django.to_create_project.dj_seed_all import DjSeedAll
from gen.python_django.to_create_project.modules.dj_module_country import DjModuleCountry
from gen.python_django.to_create_project.modules.dj_module_defaults import DjModuleDefaults
from gen.python_django.to_create_project.modules.dj_module_main import DjModuleMain
from gen.python_django.to_create_project.setting_file.dj_allowed_hosts import DjAllowedHosts
from gen.python_django.to_create_project.setting_file.dj_database import DjDatabase
from gen.python_django.to_create_project.setting_file.dj_debug import DjDebug
from gen.python_django.to_create_project.setting_file.dj_email import DjEmail
from gen.python_django.to_create_project.setting_file.dj_secret_key import DjSecretKey
from gen.python_django.to_create_project.modules.dj_module_auth import DjModuleAuth
from gen.python_django.to_create_project.modules.dj_module_devs import DjModuleDevs
from gen.python_django.to_create_project.modules.dj_module_users import DjModuleUsers
from gen.python_django.to_create_project.dj_page_home import DjPageHome
from gen.python_django.to_create_project.dj_api_doc import DjApiDoc
from gen.python_django.to_create_project.dj_djangorestframework_jsonapi import DjDjangorestframeworkJsonapi
from gen.python_django.to_create_project.dj_postgres import DjPostgre
from gen.python_django.to_create_project.dj_django import DjDjango
from gen.python_django.to_create_project.dj_env import DjEnv
from gen.python_django.to_create_project.dj_gitignore import DjIgnore
from gen.python_django.to_create_project.dj_requirements_txt import DjRequirementsTxt
from gen.python_django.to_create_project.dj_command_line import DjCommandLine
from gen.python_django.to_create_project.dj_passenger_wsgi import DjPassengerWSGI
from gen.python_django.to_create_project.dj_readme import DjReadme
from gen.python_django.to_create_project.dj_todo_md import DjTodoMD
from gen.python_django.to_create_project.dj_static_files import DjStaticFiles
from gen.python_django.to_create_project.setting_file.dj_time_zone_language import DjTimeZoneLanguage
from gen.python_django.to_create_project.statics.dj_generate_media import DjGenerateMedia


load_dotenv()


DEFAULT_DJANGO_COMPONENTS = [
    "api_route",
    "api_serializer",
    "api_wiewset",
    "api_model",
    "api_service",
]


def _full_path(base_path: str, project_name: str) -> str:
    return f"{base_path.rstrip('/')}/{project_name}"


def _normalize_columns(columns: str | list[dict[str, Any]]) -> list[dict[str, Any]]:
    if isinstance(columns, str):
        return HelperColumns.parse_columns_input(columns)
    return columns


def create_python_django_project_service(
    project_name: str,
    project_path: str,
    app_main: str = "main",
) -> dict[str, Any]:
    from helpers.helper_string import normalize_project_name


    full_path = _full_path(project_path, project_name)
    project_name_format = normalize_project_name(project_name)
    domain_name = HelperDjDomain.helper_domain_name(project_name)
    password = os.getenv("PASSWORD", "")
    
    
    # CommandLine & return venv_python
    obj = DjCommandLine()
    venv_python = obj.invoke(full_path, project_name_format, app_main)
    
    
    # Gitignore
    gitignore = DjIgnore()
    gitignore.invoke(full_path)
    
    
    # PassengerWSGI
    obj = DjPassengerWSGI()
    obj.invoke(full_path, app_main)
    
    
    
    # Readme
    obj = DjReadme()
    obj.invoke(full_path, project_name, project_name_format, domain_name)
    
    # FileTODO
    obj = DjTodoMD()
    obj.invoke(full_path, project_name)
    
    
    # Django
    obj = DjDjango()
    obj.invoke(full_path, project_name_format, app_main, venv_python)
    
    
    # Faker
    obj = DjFaker()
    obj.invoke(full_path, venv_python)
    
    
    # Env
    obj = DjEnv()
    obj.invoke(full_path, project_name_format, project_name, domain_name, app_main, venv_python)
    
    
    # Secret Key
    obj = DjSecretKey()
    obj.invoke(full_path, app_main, venv_python)
    
    
    # Debug
    obj = DjDebug()
    obj.invoke(full_path, app_main)
    
    
    # Allowed Hosts
    obj = DjAllowedHosts()
    obj.invoke(full_path, app_main)
    
    
    # Databases
    obj = DjDatabase()
    obj.invoke(full_path, app_main, project_name_format)
    
    
    # Time Zone and Language Code
    obj = DjTimeZoneLanguage()
    obj.invoke(full_path, app_main)
    
    
    # Emails
    obj = DjEmail()
    obj.invoke(full_path, app_main)
        
    
    # Media
    obj = DjGenerateMedia()
    obj.invoke(full_path, project_name_format, app_main, venv_python)
    
    
    # Static Files
    obj = DjStaticFiles()
    obj.invoke(full_path, app_main)
    
    
    # Postgre
    obj = DjPostgre()
    obj.invoke(full_path, project_name_format, app_main, venv_python)
    
    
    # API Doc
    obj = DjApiDoc()
    obj.invoke(full_path, project_name_format, app_main, venv_python)
    
    
    # Core FileInit
    obj = DjCoreFileInit()
    obj.invoke(full_path)
    
    
    # Cors
    obj = DjCors()
    obj.invoke(full_path, project_name_format, app_main, venv_python)
    
    
    # Gunicorn Whitenoise
    obj = DjGunicornAndWhitenoise()
    obj.invoke(full_path, app_main, venv_python)
    
    
    # File Helpers
    obj = DjFileHelpers()
    obj.invoke(full_path)
    
    
    # Core - Http
    obj = DjHttp()
    obj.invoke(full_path)
    
    
    # Core - Message Channel
    obj = DjMessageChannel()
    obj.invoke(full_path)
    
    
    # Core - Models
    obj = DjCoreModels()
    obj.invoke(full_path)
    
    
    # Home Page
    obj = DjPageHome()
    obj.invoke(full_path, project_name_format, app_main)
    
    # Module Main
    obj = DjModuleMain()
    obj.invoke(full_path)
    
    
    # Module - User
    obj = DjModuleUsers()
    obj.invoke(full_path, project_name, project_name_format, app_main, domain_name)
    

    # Module - Auth
    obj = DjModuleAuth()
    obj.invoke(full_path)
    
    
    # Djangorestframework Json API
    obj = DjDjangorestframeworkJsonapi()
    obj.invoke(full_path, venv_python, app_main)
    

    # Module - Devs
    obj = DjModuleDevs()
    obj.invoke(full_path, project_name_format, app_main, venv_python)
    
    
    # Module - Devs
    obj = DjModuleCountry()
    obj.invoke(full_path, app_main)
    
    
    # Modules Fakes
    obj = DjModuleDefaults()
    obj.invoke(full_path, app_main)
    
    
    # Seed All
    obj = DjSeedAll()
    obj.invoke(full_path)
    
    
    # CronJobs
    obj = DjCelery()
    obj.invoke(full_path, project_name_format, app_main, venv_python)
    
    
    # Logging
    obj = DjCustomLogging()
    obj.invoke(full_path, project_name_format, app_main, venv_python)
    
    
    # Postman
    obj = DjPostman()
    obj.invoke(full_path, project_name, domain_name, password)
    
    
    # Api - Response
    obj = DjApiResponse()
    obj.invoke(full_path)
    
    
    # Requirements
    obj = DjRequirementsTxt()
    obj.invoke(full_path, venv_python)
    
    
    
    

    return {
        "generator": "python_django_project",
        "project_name": project_name,
        "project_name_format": project_name_format,
        "app_name": app_main,
        "full_path": full_path,
    }





def create_python_django_crud_service(
    full_path: str,
    app_main: str,
    singular_name: str,
    plural_name: str,
    columns: str | list[dict[str, Any]],
    components: list[str] | None = None,
) -> dict[str, Any]:
    

    normalized_columns = _normalize_columns(columns)
    selected_components = components or DEFAULT_DJANGO_COMPONENTS

    obj = StandardModuleCrudPythonDjango()
    obj.invoke(
        full_path,
        app_main,
        singular_name,
        plural_name,
        normalized_columns,
        selected_components,
    )

    return {
        "generator": "python_django_crud",
        "full_path": full_path,
        "app_main": app_main,
        "singular_name": singular_name,
        "plural_name": plural_name,
        "components": selected_components,
        "columns": normalized_columns,
    }




def create_react_project_service(
    project_name: str,
    project_path: str,
) -> dict[str, Any]:
    from gen.react.to_create_project.file_helpers.generate_helpers import (
        generate_helpers,
    )
    from gen.react.to_create_project.generate_by_command_line import (
        generate_by_command_line as generate_react_by_command_line,
    )
    from gen.react.to_create_project.generate_env import (
        generate_env as generate_react_env,
    )
    from gen.react.to_create_project.generate_folder_api import generate_folder_api
    from gen.react.to_create_project.generate_gitignore import (
        generate_gitignore as generate_react_gitignore,
    )
    from gen.react.to_create_project.generate_images import generate_images
    from gen.react.to_create_project.generate_index_html import generate_index_html
    from gen.react.to_create_project.generate_module_auth import generate_module_auth
    from gen.react.to_create_project.generate_module_dashboard import (
        generate_module_dashboard,
    )
    from gen.react.to_create_project.generate_module_profile import (
        generate_module_profile,
    )
    from gen.react.to_create_project.generate_module_public import generate_module_public
    from gen.react.to_create_project.generate_modules import generate_modules
    from gen.react.to_create_project.generate_private_layouts import (
        generate_private_layouts,
    )
    from gen.react.to_create_project.generate_public_layouts import (
        generate_public_layouts,
    )
    from gen.react.to_create_project.generate_react_router import (
        generate_react_router,
    )
    from gen.react.to_create_project.generate_readme import (
        generate_readme as generate_react_readme,
    )
    from gen.react.to_create_project.generate_redux import generate_redux
    from gen.react.to_create_project.generate_styles import generate_styles
    from gen.react.to_create_project.generate_translate import generate_translate
    from gen.react.to_create_project.components.generate_components import (
        generate_components,
    )
    from gen.react.to_create_project.role_permissions.generate_helper_allowed_paths import (
        generate_helper_allowed_paths,
    )
    from gen.react.to_create_project.role_permissions.generate_helper_build_accessible_nav import (
        generate_generate_helper_build_accessible_nav,
    )
    from gen.react.to_create_project.role_permissions.generate_helper_role_menu_access import (
        generate_helper_role_menu_access,
    )

    full_path = _full_path(project_path, project_name)

    generate_react_by_command_line(full_path)
    generate_styles(full_path)
    generate_images(full_path)
    generate_private_layouts(full_path)
    generate_public_layouts(full_path)
    generate_module_public(full_path)
    generate_react_router(full_path)
    generate_components(full_path)
    generate_module_dashboard(full_path)
    generate_module_auth(full_path, project_name)
    generate_module_profile(full_path)
    generate_modules(full_path)
    generate_redux(full_path)
    generate_helpers(full_path)
    generate_translate(full_path)
    generate_react_env(full_path)
    generate_react_gitignore(full_path)
    generate_react_readme(full_path)
    generate_index_html(full_path)
    generate_folder_api(full_path)
    generate_helper_allowed_paths(full_path)
    generate_generate_helper_build_accessible_nav(full_path)
    generate_helper_role_menu_access(full_path)

    return {
        "generator": "react_project",
        "project_name": project_name,
        "full_path": full_path,
    }




def create_php_project_service(
    project_name: str,
    project_path: str,
) -> dict[str, Any]:
    from gen.php_laravel.to_create_project.images.generate_company_logos import (
        generate_company_logos,
    )
    from gen.php_laravel.to_create_project.updates.update_app_php import update_app_php
    from gen.php_laravel.to_create_project.updates.update_bootstrap_app_php import (
        update_bootstrap_app_php,
    )
    from gen.php_laravel.to_create_project.updates.update_gitignore import update_gitignore
    from gen.php_laravel.to_create_project.updates.update_model_user_php import (
        update_model_user,
    )
    from gen.php_laravel.to_create_project.updates.update_readme import update_readme
    from gen.php_laravel.to_create_project.updates.update_welcome_blade import (
        update_welcome_blade,
    )
    from gen.php_laravel.to_create_project.updates.update_database import (
        update_database,
    )
    
    from gen.php_laravel.to_create_project.updates.update_envs import (
        update_envs,
    )
    
    from gen.php_laravel.to_create_project.exceptions.generate_exception_handler_response import (
        generate_exception_handler_response
    )

    # Variables
    full_path = _full_path(project_path, project_name)
    domain_name = HelperDjDomain.helper_domain_name(project_name)
    password = os.getenv("PASSWORD", "")
    
    # Command Line
    obj = LaravelByCommandLine()
    obj.invoke(full_path)
    
    
    # Snappy
    obj = LaravelSnappy()
    obj.invoke(full_path)
    
    
    # FPDFMerge
    obj = LaravelFpdfMerge()
    obj.invoke(full_path)
    
    
    # MaatwebsiteExcel
    obj = LaravelMaatwebsiteExcel()
    obj.invoke(full_path)
    
    
    # Enums
    obj = LaravelEnums()
    obj.invoke(full_path, project_name, domain_name, password)
    
    
    # BatchProcesses
    obj = LaravelBatchProcesses()
    obj.invoke(full_path)
    
    
    # DefaultRolePermissions
    obj = LaravelDefaultRolePermissions()
    obj.invoke(full_path)
    
    
    # TraitApiResponse
    obj = LaravelTraitApiResponse()
    obj.invoke(full_path)
    
    
    # TraitTracksUsers
    obj = LaravelTraitTracksUsers()
    obj.invoke(full_path)
    
    # ModuleAuth
    obj = LaravelModuleAuth()
    obj.invoke(full_path)
    
    
    # UpdateRouteApiPhp
    obj = LaravelUpdateRouteApiPhp()
    obj.invoke(full_path)
    
    
    # Shared
    obj = LaravelShared()
    obj.invoke(full_path)
    
    
    
    # Utilities
    obj = LaravelUtilities()
    obj.invoke(full_path)
    
    
    
    update_model_user(full_path)
    update_role_user_model(full_path)
    update_ability_user_model(full_path)
    update_app_php(full_path)
    update_bootstrap_app_php(full_path)
    update_readme(full_path)
    update_gitignore(full_path)
    
    
    # Module Report Summary
    obj = LaravelModuleDashboard()
    obj.invoke(full_path)
    
    # Module Dev
    obj = LaravelModuleDev()
    obj.invoke(full_path)
    
    
    
    generate_company_logos(full_path)
    update_welcome_blade(full_path, project_name, domain_name)
    
    
    
    obj = LaravelPostman()
    obj.invoke(full_path, project_name, domain_name, password)
    
    
    
    update_database(full_path)
    update_envs(full_path, project_name, domain_name)
    generate_exception_handler_response(full_path)
    generate_query_filter(full_path)
    generate_test_mail(full_path)
    generate_base_api_request(full_path)
    generate_api_controller(full_path)
    update_app_service_provider(full_path)
    
    
    
    # Spatie
    obj = LaravelSpatie()
    obj.invoke(full_path)    
    
    
    # Fake Data
    obj = LaravelModuleFakeData()
    obj.invoke(full_path)
    
    
    
    

    return {
        "generator": "php_project",
        "project_name": project_name,
        "full_path": full_path,
    }
