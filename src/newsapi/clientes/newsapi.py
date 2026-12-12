"""Consultar NewsAPI y devolver los resultados como datos del dominio.

Este módulo no imprime nada ni lee el .env: recibe la clave y la URL como
argumentos y, si algo falla, lanza una excepción de ``newsapi.dominio``.

Funciones exportadas:
    buscar_noticias -- busca noticias sobre un tema y devuelve el resultado.
"""

import requests

from newsapi.dominio import (
    Articulo,
    ErrorClaveFaltante,
    ErrorClaveInvalida,
    ErrorConexion,
    ErrorPeticion,
    ErrorRespuesta,
    ErrorTiempoAgotado,
    ResultadoBusqueda,
)

SERVICIO = "NewsAPI"


def buscar_noticias(
    tema: str,
    clave: str | None,
    url: str,
    cantidad: int = 10,
    idioma: str | None = None,
) -> ResultadoBusqueda:
    """Buscar noticias sobre un tema en NewsAPI.

    Las noticias se ordenan de la más reciente a la más antigua.

    Argumentos:
    tema -- texto a buscar (parámetro ``q`` de NewsAPI).
    clave -- clave de NewsAPI.
    url -- endpoint de búsqueda de NewsAPI.
    cantidad -- número máximo de noticias a devolver (por defecto 10).
    idioma -- código ISO 639-1 del idioma, p. ej. ``'es'``; si es None
        no se filtra por idioma.

    Excepciones:
    ErrorClaveFaltante -- ``clave`` está vacía.
    ErrorClaveInvalida -- NewsAPI rechazó la clave.
    ErrorConexion -- no se pudo conectar con NewsAPI.
    ErrorTiempoAgotado -- NewsAPI tardó más de 10 segundos.
    ErrorRespuesta -- la respuesta no es JSON o trae un error.
    ErrorPeticion -- cualquier otro fallo de la petición.
    """
    if not clave:
        raise ErrorClaveFaltante(
            "Falta NEWSAPI_KEY en el archivo .env", servicio=SERVICIO
        )

    parametros = {"q": tema, "pageSize": cantidad, "sortBy": "publishedAt"}
    if idioma:
        parametros["language"] = idioma

    try:
        respuesta = requests.get(
            url,
            params=parametros,
            headers={"X-Api-Key": clave},
            timeout=10,
        )
        datos = respuesta.json()
    except requests.exceptions.ConnectionError as e:
        raise ErrorConexion(str(e), servicio=SERVICIO) from e
    except requests.exceptions.Timeout as e:
        raise ErrorTiempoAgotado(str(e), servicio=SERVICIO) from e
    except requests.exceptions.JSONDecodeError as e:
        raise ErrorRespuesta(respuesta.status_code, servicio=SERVICIO) from e
    except requests.exceptions.RequestException as e:
        raise ErrorPeticion(str(e), servicio=SERVICIO) from e

    if datos.get("code") == "apiKeyInvalid":
        raise ErrorClaveInvalida(datos.get("message", ""), servicio=SERVICIO)

    if datos.get("status") != "ok":
        raise ErrorRespuesta(
            respuesta.status_code,
            datos.get("code"),
            datos.get("message"),
            servicio=SERVICIO,
        )

    return ResultadoBusqueda(
        tema=tema,
        total=datos.get("totalResults", 0),
        articulos=[Articulo.desde_json(a) for a in datos.get("articles", [])],
    )
