"""Clientes de servicios externos: NewsAPI y OpenRouter.

Cada módulo sabe hablar con un servicio y nada más. Solo los usa la capa
``servicios``.
"""

from newsapi.clientes.newsapi import buscar_noticias
from newsapi.clientes.openrouter import enviar_prompt

__all__ = ["buscar_noticias", "enviar_prompt"]
