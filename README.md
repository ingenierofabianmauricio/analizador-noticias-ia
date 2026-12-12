# analizador-noticias-ia

CLI en Python que busca las últimas noticias de un tema con [NewsAPI](https://newsapi.org) y analiza sus titulares con IA ([OpenRouter](https://openrouter.ai)) a partir de una pregunta.

Primero imprime los títulos de las noticias encontradas y después la respuesta de la IA, que solo recibe esos títulos.

## Requisitos

- Python 3.13 o superior
- [uv](https://docs.astral.sh/uv/)
- Una clave de [NewsAPI](https://newsapi.org/register)
- Una clave de [OpenRouter](https://openrouter.ai/keys)

## Instalación

```bash
git clone https://github.com/ingenierofabianmauricio/analizador-noticias-ia.git
cd analizador-noticias-ia
uv sync
```

`uv sync` crea el entorno virtual `.venv` e instala las dependencias.

## Configuración

Crea un archivo `.env` en la raíz del proyecto:

```env
NEWSAPI_KEY=tu_clave_de_newsapi
OPEN_ROUTER_API_KEY=tu_clave_de_openrouter
```

Variables disponibles:

| Variable | Obligatoria | Por defecto | Descripción |
|---|---|---|---|
| `NEWSAPI_KEY` | Sí | — | Clave de NewsAPI |
| `OPEN_ROUTER_API_KEY` | Sí, para el análisis | — | Clave de OpenRouter |
| `OPEN_ROUTER_MODEL` | No | `openrouter/free` | Modelo de OpenRouter (p. ej. `openai/gpt-4.1`) |
| `BASE_URL` | No | `https://newsapi.org/v2/everything` | Endpoint de búsqueda de NewsAPI |
| `OPEN_ROUTER_BASE_URL` | No | `https://openrouter.ai/api/v1` | URL de la API de OpenRouter |

El modelo `openrouter/free` es gratuito: OpenRouter elige en cada petición un modelo gratuito disponible.

El `.env` está en el `.gitignore`: no lo subas al repositorio.

## Uso

```bash
uv run newsapi [tema] [--pregunta PREGUNTA] [--cantidad N]
```

| Argumento | Por defecto | Descripción |
|---|---|---|
| `tema` | `python` | Tema de las noticias a buscar |
| `--pregunta` | `¿Qué piensas de Python?` | Pregunta para la IA sobre los titulares |
| `--cantidad` | `10` | Número de noticias |

Ejemplos:

```bash
# Valores por defecto: 10 noticias sobre "python"
uv run newsapi

# Tema, pregunta y cantidad propios
uv run newsapi rust --pregunta "¿Qué tendencias ves?" --cantidad 5

# Como módulo
uv run python -m newsapi

# Ayuda
uv run newsapi --help
```

Si falla la IA (por ejemplo, porque falta la clave de OpenRouter o el modelo está saturado), las noticias se muestran igual y solo se avisa del error.

## Estructura

```
src/newsapi/
├── __main__.py      # Punto de entrada y argumentos de línea de comandos
├── clientes/        # Llamadas a NewsAPI y OpenRouter
├── config/          # Lectura del .env
├── dominio/         # Modelos, artículos y errores
├── presentacion/    # Salida por consola
└── servicios/       # Búsqueda y análisis de noticias
```

## Desarrollo

```bash
uv run ruff check .
uv run ruff format .
```
