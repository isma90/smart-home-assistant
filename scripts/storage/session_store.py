import json
from typing import Optional

import redis

from scripts.models.schemas import Session, Message
from scripts.models.enums import MessageRole


class SessionStore:
    """
    Abstracción para almacenar y recuperar sesiones de chat en Redis.
    """

    def __init__(self, client: redis.Redis):
        """
        Inicializa el store de sesiones.

        Args:
            client: Cliente Redis configurado
        """
        self.client = client

    def _get_session_key(self, user_id: str) -> str:
        """Genera la clave de sesión para un usuario."""
        return f"session:{user_id}:messages"

    def _get_user_key(self, user_id: str) -> str:
        """Genera la clave de usuario."""
        return f"user:{user_id}"

    def save_session(self, session: Session) -> None:
        """
        Guarda una sesión en Redis.

        Args:
            session: Sesión a guardar
        """
        session_key = self._get_session_key(session.user_id)
        user_key = self._get_user_key(session.user_id)

        # Serializar mensajes
        messages_data = [
            {
                "role": msg.role,
                "content": msg.content,
                "timestamp": msg.timestamp.isoformat(),
            }
            for msg in session.messages
        ]

        # Guardar mensajes
        self.client.set(
            session_key,
            json.dumps(messages_data),
        )

        # Guardar metadata del usuario
        user_data = {
            "user_id": session.user_id,
            "user_name": session.user_name,
            "created_at": session.created_at.isoformat(),
            "updated_at": session.updated_at.isoformat(),
        }
        self.client.set(
            user_key,
            json.dumps(user_data),
        )

    def load_session(self, user_id: str) -> Optional[Session]:
        """
        Carga una sesión desde Redis.

        Args:
            user_id: ID del usuario

        Returns:
            Sesión del usuario o None si no existe
        """
        session_key = self._get_session_key(user_id)
        user_key = self._get_user_key(user_id)

        # Cargar mensajes
        messages_json = self.client.get(session_key)
        if not messages_json:
            return None

        # Cargar metadata del usuario
        user_json = self.client.get(user_key)
        if not user_json:
            return None

        messages_data = json.loads(messages_json)
        user_data = json.loads(user_json)

        # Reconstruir objetos Message
        messages = [
            Message(
                role=MessageRole(msg["role"]),
                content=msg["content"],
                timestamp=msg.get("timestamp"),
            )
            for msg in messages_data
        ]

        session = Session(
            user_id=user_data["user_id"],
            user_name=user_data["user_name"],
            messages=messages,
            created_at=user_data["created_at"],
            updated_at=user_data["updated_at"],
        )

        return session

    def create_session(self, user_id: str, user_name: str) -> Session:
        """
        Crea una nueva sesión para un usuario.

        Args:
            user_id: ID único del usuario
            user_name: Nombre del usuario

        Returns:
            Nueva sesión vacía
        """
        session = Session(user_id=user_id, user_name=user_name)
        self.save_session(session)
        return session

    def delete_session(self, user_id: str) -> None:
        """
        Elimina la sesión de un usuario.

        Args:
            user_id: ID del usuario
        """
        self.client.delete(self._get_session_key(user_id))
        self.client.delete(self._get_user_key(user_id))

    def get_all_users(self) -> list[str]:
        """
        Obtiene todos los usuarios con sesiones activas.

        Returns:
            Lista de nombres de usuarios
        """
        pattern = "user:*"
        keys = self.client.keys(pattern)
        users = []
        for key in keys:
            user_data = json.loads(self.client.get(key))
            users.append(user_data["user_name"])
        return users
