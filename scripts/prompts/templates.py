"""
Templates de prompts reutilizables usando LangChain.
"""

from langchain_core.prompts import (
    ChatPromptTemplate,
    MessagesPlaceholder,
    SystemMessagePromptTemplate,
    HumanMessagePromptTemplate,
)

from .system_prompts import DEFAULT_SYSTEM_PROMPT


def build_chat_prompt_template() -> ChatPromptTemplate:
    """
    Construye el template de prompt para el chat multi-usuario.

    El template incluye:
    1. Mensaje del sistema (instrucciones del asistente)
    2. Placeholder para el historial de mensajes (chat_history)
    3. Mensaje actual del usuario (input)

    Returns:
        ChatPromptTemplate configurado
    """
    prompt = ChatPromptTemplate.from_messages([
        SystemMessagePromptTemplate.from_template(DEFAULT_SYSTEM_PROMPT),
        MessagesPlaceholder(variable_name="chat_history"),
        HumanMessagePromptTemplate.from_template("{input}"),
    ])

    return prompt
