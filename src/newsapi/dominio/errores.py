"""Definir las excepciones propias del proyecto.

Todas heredan de ``ErrorAplicacion``, así quien llama puede capturarlas
juntas con un solo ``except ErrorAplicacion``. Cada una guarda en
``servicio`` qué servicio externo falló (p. ej. ``"NewsAPI"`` u
``"OpenRouter"``), para que el mensaje al usuario sea preciso.

Clases exportadas:
    ErrorAplicacion -- base de todos los errores del proyecto.
    ErrorClaveFaltante -- falta una clave en el archivo .env.
    ErrorClaveInvalida -- el servicio rechazó la clave.
    ErrorConexion -- no se pudo conectar con el servicio.
    ErrorTiempoAgotado -- el servicio tardó demasiado en responder.
    ErrorLimiteExcedido -- se superó el límite de peticiones (HTTP 429).
    ErrorRespuesta -- el servicio respondió con un error o algo inesperado.
    ErrorPeticion -- cualquier otro fallo al hacer la petición.
"""


class ErrorAplicacion(Exception):
    """Base de todas las excepciones del proyecto.

    Atributos:
    servicio -- nombre del servicio que falló, o None si no aplica.
    """

    def __init__(self, mensaje: str = "", *, servicio: str | None = None):
        super().__init__(mensaje)
        self.servicio = servicio


class ErrorClaveFaltante(ErrorAplicacion):
    """Señalar que falta una clave en el archivo .env."""


class ErrorClaveInvalida(ErrorAplicacion):
    """Señalar que el servicio rechazó la clave."""


class ErrorConexion(ErrorAplicacion):
    """Señalar que no se pudo conectar con el servicio (internet o DNS)."""


class ErrorTiempoAgotado(ErrorAplicacion):
    """Señalar que el servicio no respondió dentro del tiempo límite."""


class ErrorLimiteExcedido(ErrorAplicacion):
    """Señalar que el servicio rechazó la petición por exceso de uso (HTTP 429).

    Pasa a menudo con los modelos gratuitos de OpenRouter cuando el
    proveedor está saturado o se alcanzó el límite diario.
    """


class ErrorRespuesta(ErrorAplicacion):
    """Señalar que el servicio devolvió un error o una respuesta no válida.

    Atributos:
    codigo_http -- código HTTP de la respuesta.
    codigo -- código de error del servicio, o None si no vino.
    mensaje -- mensaje de error del servicio, o None si no vino.
    """

    def __init__(
        self,
        codigo_http: int,
        codigo: str | None = None,
        mensaje: str | None = None,
        *,
        servicio: str | None = None,
    ):
        super().__init__(mensaje or f"HTTP {codigo_http}", servicio=servicio)
        self.codigo_http = codigo_http
        self.codigo = codigo
        self.mensaje = mensaje


class ErrorPeticion(ErrorAplicacion):
    """Señalar cualquier otro fallo de la petición."""
