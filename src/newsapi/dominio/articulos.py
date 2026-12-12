"""Funciones auxiliares para trabajar con listas de artículos.

No hacen peticiones ni imprimen nada: reciben artículos (por ejemplo,
``resultado.articulos``) y devuelven datos nuevos.

Funciones exportadas:
    obtener_fuentes_unicas -- devuelve los medios distintos de una lista.
    obtener_articulos_por_fuente -- filtra los artículos de un medio.
    calcular_tiempo_lectura -- estima los minutos de lectura de cada artículo.
    obtener_extracto -- devuelve los primeros caracteres del cuerpo de un artículo.
"""

import math
import re
from functools import partial

from newsapi.dominio.modelos import Articulo

# Aviso con el que NewsAPI corta el contenido, p. ej. "… [+2345 chars]".
_CARACTERES_OCULTOS = re.compile(r"\[\+(\d+) chars\]")

# Media aproximada de caracteres por palabra, contando el espacio.
_CARACTERES_POR_PALABRA = 6


def obtener_fuentes_unicas(articulos: list[Articulo]) -> list[str]:
    """Devolver los nombres de los medios sin repetir.

    Se conserva el orden en que aparece cada medio por primera vez.
    Los artículos sin fuente (``fuente`` es None o vacío) se ignoran.

    Argumentos:
    articulos -- lista de artículos a revisar.
    """
    con_fuente = filter(lambda articulo: articulo.fuente, articulos)
    fuentes = (articulo.fuente for articulo in con_fuente)
    # dict.fromkeys quita los repetidos y conserva el orden de aparición.
    return list(dict.fromkeys(fuentes))


def obtener_articulos_por_fuente(
    articulos: list[Articulo], fuente: str
) -> list[Articulo]:
    """Devolver solo los artículos publicados por ``fuente``.

    La comparación ignora mayúsculas y espacios al inicio o al final,
    así ``"bbc news"`` encuentra los artículos de ``"BBC News"``.

    Argumentos:
    articulos -- lista de artículos a filtrar.
    fuente -- nombre del medio a buscar.
    """
    buscada = fuente.strip().casefold()
    return list(
        filter(
            lambda articulo: (
                articulo.fuente is not None
                and articulo.fuente.strip().casefold() == buscada
            ),
            articulos,
        )
    )


def calcular_tiempo_lectura(
    articulos: list[Articulo], palabras_por_minuto: int = 200
) -> list[int]:
    """Estimar cuántos minutos se tarda en leer cada artículo.

    Devuelve una lista con los minutos de cada artículo, en el mismo orden
    que ``articulos``. Los minutos se redondean hacia arriba y nunca son
    menos de 1.

    Se cuentan las palabras del título, la descripción y el contenido.
    Como NewsAPI corta el contenido, los caracteres que avisa como ocultos
    (``"[+2345 chars]"``) se convierten en palabras estimadas.

    Argumentos:
    articulos -- lista de artículos a medir.
    palabras_por_minuto -- velocidad de lectura (por defecto 200, la de
        un adulto leyendo con atención).
    """
    calcular = partial(_minutos_de_lectura, palabras_por_minuto=palabras_por_minuto)
    return list(map(calcular, articulos))


def _minutos_de_lectura(articulo: Articulo, palabras_por_minuto: int) -> int:
    """Calcular los minutos de lectura de un solo artículo."""
    contenido = articulo.contenido or ""
    oculto = _CARACTERES_OCULTOS.search(contenido)
    if oculto:
        contenido = contenido[: oculto.start()]

    texto = " ".join(filter(None, (articulo.titulo, articulo.descripcion, contenido)))
    palabras = len(texto.split())
    if oculto:
        palabras += int(oculto.group(1)) // _CARACTERES_POR_PALABRA

    return max(1, math.ceil(palabras / palabras_por_minuto))


def obtener_extracto(articulo: Articulo, longitud: int = 100) -> str:
    """Devolver los primeros ``longitud`` caracteres del cuerpo del artículo.

    El cuerpo es el campo ``contenido``. Quita el aviso de corte de NewsAPI
    (``"[+2345 chars]"``) y junta los saltos de línea y espacios repetidos
    en uno solo. Si el texto se recorta, termina en ``"…"``.
    Devuelve una cadena vacía si el artículo no tiene cuerpo.

    Argumentos:
    articulo -- artículo del que se saca el extracto.
    longitud -- número máximo de caracteres (por defecto 100).
    """
    texto = articulo.contenido or ""
    texto = " ".join(_CARACTERES_OCULTOS.sub("", texto).split())
    if len(texto) <= longitud:
        return texto
    return texto[:longitud].rstrip() + "…"
