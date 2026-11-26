import re

from typing import TYPE_CHECKING, cast, Literal
from warnings import deprecated


if TYPE_CHECKING:
    from inflect import Word

try:
    import inflect
except ModuleNotFoundError:
    inflect = None


class HelperString:

    p = inflect.engine() if inflect is not None else None

    @staticmethod
    def convert_word(word: str) -> dict[str, str]:
        """
        Convierte una palabra a singular y plural
        utilizando el formato PascalCase.
        """

        clean_word = word.strip('_').strip()

        if not clean_word:
            raise ValueError("La palabra no puede estar vacía")

        words = clean_word.split('_')
        last_word = words[-1]

        singular_last = (
            HelperString.p.singular_noun(cast("Word", last_word))
            if HelperString.p is not None
            else HelperString._basic_singular(last_word)
        )

        if singular_last:

            singular_form_list = words[:-1] + [singular_last]
            plural_form_list = words

        else:

            plural_last = (
                HelperString.p.plural(cast("Word", last_word))
                if HelperString.p is not None
                else HelperString._basic_plural(last_word)
            )

            singular_form_list = words
            plural_form_list = words[:-1] + [plural_last]

        singular_form = ''.join(
            word.capitalize() for word in singular_form_list
        )

        plural_form = ''.join(
            word.capitalize() for word in plural_form_list
        )

        return {
            "singular": singular_form,
            "plural": plural_form
        }

    @staticmethod
    def _basic_plural(word: str) -> str:
        """
        Convierte una palabra a plural de forma básica.
        """

        if word.endswith("s"):
            return word

        return f"{word}s"

    @staticmethod
    def _basic_singular(word: str) -> str | Literal[False]:
        """
        Convierte una palabra a singular de forma básica.
        """

        if word.endswith("s") and len(word) > 1:
            return word[:-1]

        return False

    @staticmethod
    def normalize_project_name(project_name: str) -> str:
        """
        Normaliza el nombre del proyecto para utilizarlo
        como identificador seguro.
        """

        if not project_name:
            return ""

        # Convertir a minúsculas
        name = project_name.lower()

        # Reemplazar caracteres especiales
        name = re.sub(r"[^a-z0-9]+", "_", name)

        # Eliminar guiones bajos repetidos
        name = re.sub(r"_+", "_", name)

        # Eliminar guiones bajos al inicio y al final
        return name.strip("_")


# @@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@
# Deprecated
# @@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@


@deprecated("Cambiar a HelperString.convert_word().")
def convert_word(word):
    return HelperString.convert_word(word)


@deprecated("Cambiar a HelperString._basic_plural().")
def _basic_plural(word):
    return HelperString._basic_plural(word)


@deprecated("Cambiar a HelperString._basic_singular().")
def _basic_singular(word):
    return HelperString._basic_singular(word)


@deprecated("Cambiar a HelperString.normalize_project_name().")
def normalize_project_name(project_name):
    return HelperString.normalize_project_name(project_name)