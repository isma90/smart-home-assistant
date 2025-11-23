"""
Constructor de la cadena LangChain para el chat multi-usuario.
"""

from langchain_core.runnables import Runnable

from scripts.configs.config import get_settings
from scripts.configs.llm_factory import build_chat_model
from scripts.prompts.templates import build_chat_prompt_template


def build_chat_chain() -> Runnable:
    """
    Construye la cadena de procesamiento para el chat.

    La cadena sigue este flujo:
    1. Template de prompt (incluye sistema + historial + input)
    2. Modelo de lenguaje (ChatOpenAI)

    Entrada esperada: dict con keys "chat_history" (lista de mensajes) e "input" (str)

    Returns:
        Runnable que representa la cadena compilada
    """
    settings = get_settings()

    # Construir componentes
    prompt_template = build_chat_prompt_template()
    llm = build_chat_model(settings)

    # Compilar cadena: prompt → LLM
    chain = prompt_template | llm

    return chain
