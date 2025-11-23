from enum import Enum


class MessageRole(str, Enum):
    """Roles de los mensajes en la conversación."""
    USER = "user"
    ASSISTANT = "assistant"
    SYSTEM = "system"
