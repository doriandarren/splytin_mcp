import os
from gen.python_django.to_create_project.postman.helpers.helper_dj_postman_crud import HelperDjPostmanCrud
from gen.python_django.to_create_project.postman.helpers.helper_dj_postman_fixed import HelperDjPostmanFixed


class HelperDjPostman:

    @staticmethod
    def create_crud(
        name: str,
        endpoint: str,
        attributes: dict,
        relationships: dict | None = None,
        filters: list | None = None
    ) -> dict:
        """
        Genera una carpeta CRUD completa de Postman.
        """

        return {
            "name": name,
            "item": [
                HelperDjPostmanCrud.create_index(endpoint, filters),
                HelperDjPostmanCrud.create_show(endpoint),
                HelperDjPostmanCrud.create_store(
                    endpoint, attributes, relationships
                ),
                HelperDjPostmanCrud.create_update(
                    endpoint, attributes, relationships
                ),
                HelperDjPostmanCrud.create_delete(endpoint)
            ]
        }

    @staticmethod
    def create_authentication(
        domain_name: str,
        password: str
    ) -> dict:
        """
        Genera la carpeta Authentication de Postman.
        """

        return {
            "name": "Authentication",
            "item": [
                HelperDjPostmanFixed.create_auth_reset_password(domain_name),
                HelperDjPostmanFixed.create_auth_register(domain_name, password),
                HelperDjPostmanFixed.create_auth_login(domain_name, password),
                HelperDjPostmanFixed.create_auth_show(),
                HelperDjPostmanFixed.create_auth_logout()
            ]
        }




    @staticmethod
    def create_shared(domain_name: str, password: str) -> dict:
        """
        Genera la carpeta SHARED con todos los CRUD de Postman.
        """

        return {
            "name": "SHARED",
            "item": [

                # Abilities
                HelperDjPostman.create_crud(
                    name="Abilities",
                    endpoint="abilities",
                    attributes={
                        "name": "New name",
                        "label": "New label"
                    },
                    relationships={
                        "ability_group": {
                            "data": {"id": "1"}
                        }
                    },
                    filters=[
                        {
                            "key": "include",
                            "value": "",
                            "disabled": True
                        },
                        {
                            "key": "filter[ability_group_id]",
                            "value": "1",
                            "disabled": True
                        },
                        {
                            "key": "filter[name]",
                            "value": "roles:store",
                            "disabled": True
                        },
                        {
                            "key": "filter[label]",
                            "value": "Edita modulo",
                            "disabled": True
                        },
                        {
                            "key": "filter[created_at]",
                            "value": "2026-08-01,2026-09-20",
                            "disabled": True
                        },
                        {
                            "key": "filter[updated_at]",
                            "value": "2026-08-01,2026-09-20",
                            "disabled": True
                        },
                        *[
                            {"key": "sort", "value": field, "disabled": True}
                            for field in [
                                "ability_group_id", "name", "label",
                                "created_at", "updated_at"
                            ]
                        ]
                    ]
                ),

                # AbilityGroups
                HelperDjPostman.create_crud(
                    name="AbilityGroups",
                    endpoint="ability-groups",
                    attributes={
                        "name": "New name"
                    },
                    filters=[
                        {
                            "key": "include",
                            "value": "",
                            "disabled": True
                        },
                        {
                            "key": "filter[name]",
                            "value": "roles",
                            "disabled": True
                        },
                        {
                            "key": "filter[created_at]",
                            "value": "2026-08-01,2026-09-20",
                            "disabled": True
                        },
                        {
                            "key": "filter[updated_at]",
                            "value": "2026-08-01,2026-09-20",
                            "disabled": True
                        },
                        *[
                            {"key": "sort", "value": field, "disabled": True}
                            for field in [
                                "name", "created_at", "updated_at"
                            ]
                        ]
                    ]
                ),

                # AbilityUsers
                HelperDjPostman.create_crud(
                    name="AbilityUsers",
                    endpoint="ability-users",
                    attributes={},
                    relationships={
                        "user": {
                            "data": {"id": "1"}
                        },
                        "ability": {
                            "data": {"id": "1"}
                        }
                    },
                    filters=[
                        {
                            "key": "include",
                            "value": "",
                            "disabled": True
                        },
                        {
                            "key": "filter[user_id]",
                            "value": "1",
                            "disabled": True
                        },
                        {
                            "key": "filter[ability_id]",
                            "value": "1",
                            "disabled": True
                        },
                        {
                            "key": "filter[created_at]",
                            "value": "2026-08-01,2026-09-20",
                            "disabled": True
                        },
                        {
                            "key": "filter[updated_at]",
                            "value": "2026-08-01,2026-09-20",
                            "disabled": True
                        },
                        *[
                            {"key": "sort", "value": field, "disabled": True}
                            for field in [
                                "user_id", "ability_id",
                                "created_at", "updated_at"
                            ]
                        ]
                    ]
                ),

                # RoleUsers
                HelperDjPostman.create_crud(
                    name="RoleUsers",
                    endpoint="role-users",
                    attributes={},
                    relationships={
                        "role": {
                            "data": {"id": "1"}
                        },
                        "user": {
                            "data": {"id": "1"}
                        }
                    },
                    filters=[
                        {
                            "key": "include",
                            "value": "",
                            "disabled": True
                        },
                        {
                            "key": "filter[role_id]",
                            "value": "1",
                            "disabled": True
                        },
                        {
                            "key": "filter[user_id]",
                            "value": "1",
                            "disabled": True
                        },
                        {
                            "key": "filter[created_at]",
                            "value": "2026-08-01,2026-09-20",
                            "disabled": True
                        },
                        {
                            "key": "filter[updated_at]",
                            "value": "2026-08-01,2026-09-20",
                            "disabled": True
                        },
                        *[
                            {"key": "sort", "value": field, "disabled": True}
                            for field in [
                                "role_id", "user_id",
                                "created_at", "updated_at"
                            ]
                        ]
                    ]
                ),

                # Roles
                HelperDjPostman.create_crud(
                    name="Roles",
                    endpoint="roles",
                    attributes={
                        "name": "New name",
                        "description": "New description"
                    },
                    filters=[
                        {
                            "key": "include",
                            "value": "",
                            "disabled": True
                        },
                        {
                            "key": "filter[name]",
                            "value": "",
                            "disabled": True
                        },
                        {
                            "key": "filter[description]",
                            "value": "",
                            "disabled": True
                        },
                        {
                            "key": "filter[created_at]",
                            "value": "2026-08-01,2026-09-20",
                            "disabled": True
                        },
                        {
                            "key": "filter[updated_at]",
                            "value": "2026-08-01,2026-09-20",
                            "disabled": True
                        },
                        *[
                            {"key": "sort", "value": field, "disabled": True}
                            for field in [
                                "name", "description",
                                "created_at", "updated_at"
                            ]
                        ]
                    ]
                ),

                # Users
                HelperDjPostman.create_crud(
                    name="Users",
                    endpoint="users",
                    attributes={
                        "user_status_id": 1,
                        "name": "Admin New",
                        "email": f"admin_new@{domain_name}",
                        "email_verified_at": None,
                        "password": password,
                        "image_url": None
                    },
                    filters=[
                        {
                            "key": "include",
                            "value": "",
                            "disabled": True
                        },
                        {
                            "key": "filter[user_status_id]",
                            "value": "1",
                            "disabled": True
                        },
                        {
                            "key": "filter[name]",
                            "value": "",
                            "disabled": True
                        },
                        {
                            "key": "filter[email]",
                            "value": f"admin@{domain_name}",
                            "disabled": True
                        },
                        {
                            "key": "filter[email_verified_at]",
                            "value": "2026-08-01,2026-09-20",
                            "disabled": True
                        },
                        {
                            "key": "filter[created_at]",
                            "value": "2026-08-01,2026-09-20",
                            "disabled": True
                        },
                        {
                            "key": "filter[updated_at]",
                            "value": "2026-08-01,2026-09-20",
                            "disabled": True
                        },
                        *[
                            {"key": "sort", "value": field, "disabled": True}
                            for field in [
                                "name", "email",
                                "created_at", "updated_at"
                            ]
                        ]
                    ]
                ),

                # UserStatuses
                HelperDjPostman.create_crud(
                    name="UserStatuses",
                    endpoint="user-statuses",
                    attributes={
                        "name": "New name"
                    },
                    filters=[
                        {
                            "key": "include",
                            "value": "",
                            "disabled": True
                        },
                        {
                            "key": "filter[name]",
                            "value": "",
                            "disabled": True
                        },
                        {
                            "key": "filter[created_at]",
                            "value": "2026-08-01,2026-09-20",
                            "disabled": True
                        },
                        {
                            "key": "filter[updated_at]",
                            "value": "2026-08-01,2026-09-20",
                            "disabled": True
                        },
                        *[
                            {"key": "sort", "value": field, "disabled": True}
                            for field in [
                                "name", "created_at", "updated_at"
                            ]
                        ]
                    ]
                ),


                # Countries
                HelperDjPostman.create_crud(
                    name="Countries",
                    endpoint="countries",
                    attributes={
                        "common_name": "Spain",
                        "iso_name": "Spain",
                        "code_alpha_2": "ES",
                        "code_alpha_3": "ESP",
                        "numerical_code": "724",
                        "phone_code": "34"
                    },
                    filters=[
                        {
                            "key": "include",
                            "value": "",
                            "disabled": True
                        },
                        {
                            "key": "filter[common_name]",
                            "value": "Spain",
                            "disabled": True
                        },
                        {
                            "key": "filter[iso_name]",
                            "value": "Spain",
                            "disabled": True
                        },
                        {
                            "key": "filter[code_alpha_2]",
                            "value": "ES",
                            "disabled": True
                        },
                        {
                            "key": "filter[code_alpha_3]",
                            "value": "ESP",
                            "disabled": True
                        },
                        {
                            "key": "filter[numerical_code]",
                            "value": "724",
                            "disabled": True
                        },
                        {
                            "key": "filter[phone_code]",
                            "value": "34",
                            "disabled": True
                        },
                        {
                            "key": "filter[created_at]",
                            "value": "2026-08-01,2026-09-20",
                            "disabled": True
                        },
                        {
                            "key": "filter[updated_at]",
                            "value": "2026-08-01,2026-09-20",
                            "disabled": True
                        },
                        *[
                            {
                                "key": "sort",
                                "value": field,
                                "disabled": True
                            }
                            for field in [
                                "common_name",
                                "iso_name",
                                "code_alpha_2",
                                "code_alpha_3",
                                "numerical_code",
                                "phone_code",
                                "created_at",
                                "updated_at"
                            ]
                        ]
                    ]
                )

            ]
        }




    @staticmethod
    def build_collection(
        project_name: str,
        domain_name: str,
        password: str
    ) -> dict:
        """
        Construye la colección Postman.
        """

        content = {
            "info": HelperDjPostmanFixed.create_info(project_name),
            "item": [
                HelperDjPostman.create_authentication(
                    domain_name=domain_name,
                    password=password
                ),

                # Aquí añadiremos SHARED con los CRUD
                HelperDjPostman.create_shared(
                    domain_name=domain_name,
                    password=password
                ),

                HelperDjPostmanFixed.create_dev(),
                HelperDjPostmanFixed.create_dashboards()
            ]
        }

        return content