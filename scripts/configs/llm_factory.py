"""
Factory para crear instancias del modelo de lenguaje.
"""

from langchain_openai import ChatOpenAI

from .config import Settings


def build_chat_model(settings: Settings) -> ChatOpenAI:
    """
    Construye una instancia de ChatOpenAI con los parámetros configurados.

    Args:
        settings: Configuración de la aplicación

    Returns:
        Instancia de ChatOpenAI
    """
    return ChatOpenAI(
        api_key=settings.openai_api_key,
        model=settings.model_name,
        temperature=settings.temperature,
        max_tokens=settings.max_tokens,
    )
