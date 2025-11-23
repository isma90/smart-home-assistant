from datetime import datetime
from typing import Optional
from pydantic import BaseModel, Field

from .enums import MessageRole


class Message(BaseModel):
    """Representa un mensaje en la conversación."""
    role: MessageRole
    content: str
    timestamp: datetime = Field(default_factory=datetime.now)

    class Config:
        use_enum_values = True


class User(BaseModel):
    """Representa un usuario del sistema."""
    id: str
    name: str
    created_at: datetime = Field(default_factory=datetime.now)
    last_interaction: Optional[datetime] = None

    class Config:
        use_enum_values = True


class Session(BaseModel):
    """Representa una sesión de chat para un usuario."""
    user_id: str
    user_name: str
    messages: list[Message] = Field(default_factory=list)
    created_at: datetime = Field(default_factory=datetime.now)
    updated_at: datetime = Field(default_factory=datetime.now)

    class Config:
        use_enum_values = True

    def add_message(self, role: MessageRole, content: str) -> None:
        """Añade un mensaje a la sesión."""
        self.messages.append(Message(role=role, content=content))
        self.updated_at = datetime.now()
