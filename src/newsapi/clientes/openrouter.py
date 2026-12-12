"""Enviar un texto a un modelo de IA a través de OpenRouter.

OpenRouter es compatible con el SDK de OpenAI: basta con cambiar
``base_url`` y usar la clave de OpenRouter.

Este módulo solo sabe hablar con OpenRouter: no decide qué se le pregunta
a la IA (eso está en ``servicios/analisis.py``), no imprime nada y no lee
el .env. Si algo falla, lanza una excepción de ``newsapi.dominio``.

Funciones exportadas:
    enviar_prompt -- envía un texto al modelo y devuelve su respuesta.
"""

import openai
from openai import OpenAI

from newsapi.dominio import (
    ErrorClaveFaltante,
    ErrorClaveInvalida,
    ErrorConexion,
    ErrorLimiteExcedido,
    ErrorPeticion,
    ErrorTiempoAgotado,
)

SERVICIO = "OpenRouter"


def enviar_prompt(prompt: str, clave: str | None, url: str, modelo: str) -> str | None:
    """Enviar ``prompt`` al modelo y devolver el texto de su respuesta.

    Argumentos:
    prompt -- texto completo que se envía al modelo.
    clave -- clave de OpenRouter.
    url -- URL base de la API de OpenRouter.
    modelo -- identificador del modelo, p. ej. ``'openrouter/free'``.

    Devuelve el texto de la respuesta, o None si el modelo no respondió nada.

    Excepciones:
    ErrorClaveFaltante -- ``clave`` está vacía.
    ErrorClaveInvalida -- OpenRouter rechazó la clave.
    ErrorLimiteExcedido -- OpenRouter respondió 429 (modelo saturado o
        límite de peticiones alcanzado).
    ErrorConexion -- no se pudo conectar con OpenRouter.
    ErrorTiempoAgotado -- OpenRouter tardó demasiado en responder.
    ErrorPeticion -- cualquier otro error devuelto por OpenRouter.
    """
    if not clave:
        raise ErrorClaveFaltante(
            "Falta OPEN_ROUTER_API_KEY en el archivo .env", servicio=SERVICIO
        )

    cliente = OpenAI(base_url=url, api_key=clave)

    try:
        respuesta = cliente.responses.create(model=modelo, input=prompt)
    except openai.AuthenticationError as e:
        raise ErrorClaveInvalida(str(e), servicio=SERVICIO) from e
    except openai.RateLimitError as e:
        raise ErrorLimiteExcedido(str(e), servicio=SERVICIO) from e
    except openai.APITimeoutError as e:
        raise ErrorTiempoAgotado(str(e), servicio=SERVICIO) from e
    except openai.APIConnectionError as e:
        raise ErrorConexion(str(e), servicio=SERVICIO) from e
    except openai.OpenAIError as e:
        raise ErrorPeticion(str(e), servicio=SERVICIO) from e

    return respuesta.output_text or None
