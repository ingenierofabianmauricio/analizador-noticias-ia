"""Casos de uso del programa. Es la capa que usan las interfaces."""

from newsapi.servicios.analisis import (
    analizar_articulos,
    buscar_noticias,
    construir_prompt,
)

__all__ = ["analizar_articulos", "buscar_noticias", "construir_prompt"]
