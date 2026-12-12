"""Dominio del proyecto: qué es una noticia, qué errores pueden ocurrir
y funciones puras para trabajar con listas de artículos.

No depende de ningún otro subpaquete: ni hace peticiones ni imprime.
"""

from newsapi.dominio.articulos import (
    calcular_tiempo_lectura,
    obtener_articulos_por_fuente,
    obtener_extracto,
    obtener_fuentes_unicas,
)
from newsapi.dominio.errores import (
    ErrorAplicacion,
    ErrorClaveFaltante,
    ErrorClaveInvalida,
    ErrorConexion,
    ErrorLimiteExcedido,
    ErrorPeticion,
    ErrorRespuesta,
    ErrorTiempoAgotado,
)
from newsapi.dominio.modelos import Articulo, ResultadoBusqueda

__all__ = [
    "Articulo",
    "ErrorAplicacion",
    "ErrorClaveFaltante",
    "ErrorClaveInvalida",
    "ErrorConexion",
    "ErrorLimiteExcedido",
    "ErrorPeticion",
    "ErrorRespuesta",
    "ErrorTiempoAgotado",
    "ResultadoBusqueda",
    "calcular_tiempo_lectura",
    "obtener_articulos_por_fuente",
    "obtener_extracto",
    "obtener_fuentes_unicas",
]
