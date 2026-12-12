"""Leer la configuración del proyecto desde el archivo .env.

Nada se lee al importar este módulo: hay que llamar a ``cargar_ajustes()``.
Así las pruebas pueden crear un ``Ajustes`` a mano sin tocar el .env.

Variables del .env:
    NEWSAPI_KEY -- clave de NewsAPI (obligatoria).
    BASE_URL -- endpoint de NewsAPI (opcional).
    OPEN_ROUTER_API_KEY -- clave de OpenRouter (obligatoria para la IA).
    OPEN_ROUTER_BASE_URL -- URL de la API de OpenRouter (opcional).
    OPEN_ROUTER_MODEL -- modelo de OpenRouter (opcional).

Exporta:
    Ajustes -- la configuración ya leída.
    cargar_ajustes -- lee el .env y devuelve un ``Ajustes``.
"""

import os
from dataclasses import dataclass

from dotenv import load_dotenv

NEWSAPI_URL_POR_DEFECTO = "https://newsapi.org/v2/everything"
OPENROUTER_URL_POR_DEFECTO = "https://openrouter.ai/api/v1"
# "openrouter/free" es gratis: en cada petición OpenRouter elige un modelo
# gratuito que esté disponible. Para uno de pago, p. ej. "openai/gpt-4.1".
OPENROUTER_MODELO_POR_DEFECTO = "openrouter/free"


@dataclass(frozen=True)
class Ajustes:
    """Configuración del proyecto.

    Atributos:
    newsapi_clave -- clave de NewsAPI, o None si falta.
    newsapi_url -- endpoint de búsqueda de NewsAPI.
    openrouter_clave -- clave de OpenRouter, o None si falta.
    openrouter_url -- URL base de la API de OpenRouter.
    openrouter_modelo -- modelo que se usa en OpenRouter.
    """

    newsapi_clave: str | None
    newsapi_url: str = NEWSAPI_URL_POR_DEFECTO
    openrouter_clave: str | None = None
    openrouter_url: str = OPENROUTER_URL_POR_DEFECTO
    openrouter_modelo: str = OPENROUTER_MODELO_POR_DEFECTO


def cargar_ajustes() -> Ajustes:
    """Leer el archivo .env y las variables de entorno y devolver los ajustes."""
    load_dotenv()
    return Ajustes(
        newsapi_clave=os.getenv("NEWSAPI_KEY"),
        newsapi_url=os.getenv("BASE_URL") or NEWSAPI_URL_POR_DEFECTO,
        openrouter_clave=os.getenv("OPEN_ROUTER_API_KEY"),
        openrouter_url=os.getenv("OPEN_ROUTER_BASE_URL") or OPENROUTER_URL_POR_DEFECTO,
        openrouter_modelo=os.getenv("OPEN_ROUTER_MODEL")
        or OPENROUTER_MODELO_POR_DEFECTO,
    )
