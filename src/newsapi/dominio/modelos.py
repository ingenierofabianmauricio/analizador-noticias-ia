"""Definir las estructuras de datos del proyecto.

Clases exportadas:
    Articulo -- una noticia devuelta por NewsAPI.
    ResultadoBusqueda -- la respuesta completa de una búsqueda.
"""

from dataclasses import dataclass


@dataclass(frozen=True)
class Articulo:
    """Una noticia de NewsAPI con los campos que usa el proyecto.

    Atributos:
    titulo -- título de la noticia.
    fuente -- nombre del medio (p. ej. "BBC News"), o None.
    fecha -- fecha de publicación en formato ISO 8601, o None.
    url -- enlace a la noticia, o None.
    descripcion -- resumen corto de la noticia, o None.
    contenido -- inicio del texto de la noticia, o None. NewsAPI lo corta
        y termina con un aviso como ``"… [+2345 chars]"``.
    """

    titulo: str
    fuente: str | None = None
    fecha: str | None = None
    url: str | None = None
    descripcion: str | None = None
    contenido: str | None = None

    @classmethod
    def desde_json(cls, datos: dict) -> "Articulo":
        """Crear un Articulo a partir de un elemento de ``articles``."""
        return cls(
            titulo=datos.get("title") or "(sin título)",
            fuente=(datos.get("source") or {}).get("name"),
            fecha=datos.get("publishedAt"),
            url=datos.get("url"),
            descripcion=datos.get("description"),
            contenido=datos.get("content"),
        )


@dataclass(frozen=True)
class ResultadoBusqueda:
    """Resultado de una búsqueda en NewsAPI.

    Atributos:
    tema -- texto que se buscó.
    total -- número total de resultados que tiene NewsAPI.
    articulos -- los artículos recibidos (como máximo ``cantidad``).
    """

    tema: str
    total: int
    articulos: list[Articulo]
