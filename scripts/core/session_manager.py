from typing import Optional

from langchain_core.messages import HumanMessage, AIMessage, SystemMessage

from scripts.models.enums import MessageRole
from scripts.models.schemas import Session
from scripts.storage.session_store import SessionStore


class SessionManager:
    """
    Gestor de sesiones que abstrae las operaciones con historiales de chat.
    Facilita añadir mensajes, cargar/guardar sesiones y gestionar el contexto.
    """

    def __init__(self, session_store: SessionStore):
        """
        Inicializa el gestor de sesiones.

        Args:
            session_store: Store para persistencia
        """
        self.session_store = session_store
        self.current_session: Optional[Session] = None

    def load_user_session(self, user_id: str) -> Optional[Session]:
        """
        Carga la sesión de un usuario.

        Args:
            user_id: ID del usuario

        Returns:
            Sesión del usuario o None si no existe
        """
        session = self.session_store.load_session(user_id)
        self.current_session = session
        return session

    def add_user_message(self, message: str) -> None:
        """
        Añade un mensaje del usuario a la sesión actual.

        Args:
            message: Contenido del mensaje
        """
        if not self.current_session:
            raise RuntimeError("No hay sesión actual establecida")

        self.current_session.add_message(MessageRole.USER, message)
        self.session_store.save_session(self.current_session)

    def add_assistant_message(self, message: str) -> None:
        """
        Añade un mensaje del asistente a la sesión actual.

        Args:
            message: Contenido del mensaje
        """
        if not self.current_session:
            raise RuntimeError("No hay sesión actual establecida")

        self.current_session.add_message(MessageRole.ASSISTANT, message)
        self.session_store.save_session(self.current_session)

    def get_current_session(self) -> Optional[Session]:
        """Obtiene la sesión actual."""
        return self.current_session

    def get_chat_history(self) -> list:
        """
        Obtiene el historial de mensajes en formato compatible con LangChain.

        Returns:
            Lista de mensajes de LangChain (HumanMessage, AIMessage, SystemMessage)
        """
        if not self.current_session:
            return []

        langchain_messages = []
        for msg in self.current_session.messages:
            if msg.role == MessageRole.USER:
                langchain_messages.append(HumanMessage(content=msg.content))
            elif msg.role == MessageRole.ASSISTANT:
                langchain_messages.append(AIMessage(content=msg.content))
            elif msg.role == MessageRole.SYSTEM:
                langchain_messages.append(SystemMessage(content=msg.content))

        return langchain_messages

    def clear_current_session(self) -> None:
        """Limpia la sesión actual en memoria (pero no en Redis)."""
        self.current_session = None

    def delete_user_session(self, user_id: str) -> None:
        """
        Elimina completamente la sesión de un usuario.

        Args:
            user_id: ID del usuario
        """
        self.session_store.delete_session(user_id)
        if self.current_session and self.current_session.user_id == user_id:
            self.current_session = None
