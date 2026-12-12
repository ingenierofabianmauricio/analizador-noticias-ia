"""Casos de uso del programa: buscar noticias y analizarlas con IA.

Esta capa decide QUÉ se hace (qué se busca, qué se le pregunta a la IA y
con qué contexto) y delega el CÓMO en ``clientes``. Cualquier interfaz
(consola, un bot de Telegram, una web) puede reutilizar estas funciones.

Funciones exportadas:
    buscar_noticias -- busca noticias sobre un tema con la configuración dada.
    analizar_articulos -- responde una pregunta usando como contexto los
        primeros 100 caracteres del cuerpo de cada artículo.
    construir_prompt -- arma el texto que se envía a la IA.
"""

from newsapi import clientes
from newsapi.config import Ajustes
from newsapi.dominio import Articulo, ResultadoBusqueda, obtener_extracto

# Caracteres del texto de cada artículo que se envían a la IA.
LONGITUD_EXTRACTO = 100


def buscar_noticias(
    tema: str, ajustes: Ajustes, cantidad: int = 10
) -> ResultadoBusqueda:
    """Buscar las ``cantidad`` noticias más recientes sobre ``tema``.

    Puede lanzar cualquier ``ErrorAplicacion`` de ``newsapi.dominio``.
    """
    return clientes.buscar_noticias(
        tema,
        clave=ajustes.newsapi_clave,
        url=ajustes.newsapi_url,
        cantidad=cantidad,
    )


def analizar_articulos(
    articulos: list[Articulo], pregunta: str, ajustes: Ajustes
) -> str | None:
    """Responder ``pregunta`` usando ``articulos`` como contexto.

    De cada artículo solo se envían a la IA los primeros
    ``LONGITUD_EXTRACTO`` caracteres de su cuerpo (sin el título).
    Devuelve la respuesta, o None si el modelo no respondió nada.
    Puede lanzar cualquier ``ErrorAplicacion`` de ``newsapi.dominio``.
    """
    return clientes.enviar_prompt(
        construir_prompt(articulos, pregunta),
        clave=ajustes.openrouter_clave,
        url=ajustes.openrouter_url,
        modelo=ajustes.openrouter_modelo,
    )


def construir_prompt(articulos: list[Articulo], pregunta: str) -> str:
    """Armar el prompt: una línea por artículo y, al final, la pregunta.

    Cada línea tiene solo los primeros ``LONGITUD_EXTRACTO`` caracteres del
    cuerpo del artículo. Los artículos sin cuerpo se omiten.
    """
    extractos = filter(None, map(_extraer_cuerpo, articulos))
    contexto = "\n".join(f"- {extracto}" for extracto in extractos)
    return (
        "Basándote en estas noticias:\n"
        f"{contexto}\n\n"
        f"Pregunta: {pregunta}\n\n"
        "Responde de forma concisa en español."
    )


def _extraer_cuerpo(articulo: Articulo) -> str:
    """Devolver los primeros caracteres del cuerpo, o "" si no tiene."""
    return obtener_extracto(articulo, LONGITUD_EXTRACTO)
