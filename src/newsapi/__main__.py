"""Ejecutar el programa: buscar noticias y analizarlas con IA.

Primero imprime los títulos de las últimas noticias y después la
respuesta de la IA (OpenRouter), que solo recibe los primeros 100
caracteres del cuerpo de cada noticia.

Uso:
    uv run newsapi
    uv run newsapi rust --pregunta "¿Qué tendencias ves?" --cantidad 5
    uv run python -m newsapi
"""

import argparse

from newsapi import servicios
from newsapi.config import cargar_ajustes
from newsapi.dominio import ErrorAplicacion
from newsapi.presentacion import (
    mostrar_analisis,
    mostrar_error,
    mostrar_fin,
    mostrar_noticias,
)


def leer_argumentos() -> argparse.Namespace:
    """Leer de la línea de comandos el tema, la pregunta y la cantidad."""
    parser = argparse.ArgumentParser(
        prog="newsapi",
        description="Busca noticias y las analiza con IA.",
    )
    parser.add_argument(
        "tema", nargs="?", default="python", help="tema a buscar (por defecto: python)"
    )
    parser.add_argument(
        "--pregunta",
        default="¿Qué piensas de Python?",
        help="pregunta para la IA sobre las noticias",
    )
    parser.add_argument(
        "--cantidad", type=int, default=10, help="número de noticias (por defecto: 10)"
    )
    return parser.parse_args()


def main() -> None:
    """Punto de entrada del comando ``newsapi`` (ver pyproject.toml)."""
    argumentos = leer_argumentos()
    ajustes = cargar_ajustes()

    try:
        resultado = servicios.buscar_noticias(
            argumentos.tema, ajustes, argumentos.cantidad
        )
    except ErrorAplicacion as error:
        mostrar_error(error)
        mostrar_fin(argumentos.tema)
        return

    mostrar_noticias(resultado)

    if resultado.articulos:
        # Si falla la IA, las noticias ya se mostraron: solo avisamos del error.
        try:
            respuesta = servicios.analizar_articulos(
                resultado.articulos, argumentos.pregunta, ajustes
            )
        except ErrorAplicacion as error:
            mostrar_error(error)
        else:
            mostrar_analisis(argumentos.pregunta, respuesta)

    mostrar_fin(argumentos.tema)


if __name__ == "__main__":
    main()
