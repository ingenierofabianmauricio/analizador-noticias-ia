"""Mostrar en consola los resultados y los errores.

Es el único módulo que usa ``print``. Si mañana quieres otra salida
(un archivo, Telegram, una web), crea un módulo nuevo como este y
reutiliza ``servicios`` sin cambiarlo.

Funciones exportadas:
    mostrar_noticias -- imprime los títulos de un resultado.
    mostrar_analisis -- imprime la pregunta hecha a la IA y su respuesta.
    mostrar_error -- imprime un mensaje claro para cada tipo de error.
    mostrar_fin -- imprime el aviso de que la consulta terminó.
"""

from newsapi.dominio import (
    ErrorAplicacion,
    ErrorClaveFaltante,
    ErrorClaveInvalida,
    ErrorConexion,
    ErrorLimiteExcedido,
    ErrorPeticion,
    ErrorRespuesta,
    ErrorTiempoAgotado,
    ResultadoBusqueda,
)


def mostrar_noticias(resultado: ResultadoBusqueda) -> None:
    """Imprimir el total de resultados y los títulos numerados."""
    articulos = resultado.articulos
    print(
        f"{resultado.total} resultados para '{resultado.tema}'. "
        f"Mostrando {len(articulos)}:\n"
    )
    for i, articulo in enumerate(articulos, start=1):
        print(f"{i}. {articulo.titulo}")


def mostrar_analisis(pregunta: str, respuesta: str | None) -> None:
    """Imprimir la pregunta hecha a la IA y su respuesta."""
    print(f"\nPregunta a la IA: {pregunta}\n")
    print(respuesta or "La IA no devolvió ninguna respuesta.")


def mostrar_error(error: ErrorAplicacion) -> None:
    """Imprimir un mensaje pensado para el usuario según el tipo de error."""
    servicio = error.servicio or "el servicio"
    match error:
        case ErrorClaveFaltante():
            print(f"{error}.")
        case ErrorClaveInvalida():
            print(f"La clave de {servicio} no es válida. Revisa tu .env.")
            print(f"Detalle: {error}")
        case ErrorConexion():
            print(f"No se pudo conectar con {servicio}. Revisa tu internet o DNS.")
        case ErrorTiempoAgotado():
            print(f"{servicio} tardó demasiado en responder. Intenta de nuevo.")
        case ErrorLimiteExcedido():
            print(f"{servicio} rechazó la petición por exceso de uso (HTTP 429).")
            print(
                "Espera un momento y vuelve a intentarlo, o cambia de modelo "
                "con OPEN_ROUTER_MODEL en tu .env."
            )
        case ErrorRespuesta(codigo=None):
            print(f"Respuesta inesperada de {servicio} (HTTP {error.codigo_http}).")
        case ErrorRespuesta():
            print(
                f"Error de {servicio} {error.codigo_http} "
                f"({error.codigo}): {error.mensaje}"
            )
        case ErrorPeticion():
            print(f"Error en la petición a {servicio}: {error}")
        case _:
            print(f"Error: {error}")


def mostrar_fin(tema: str) -> None:
    """Imprimir el aviso de que la consulta sobre ``tema`` terminó."""
    print(f"\nConsulta sobre '{tema}' finalizada.")
