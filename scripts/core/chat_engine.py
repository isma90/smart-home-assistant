"""
Motor de chat que orquesta la conversación multi-usuario.
"""

from typing import Optional

from langchain_core.runnables import Runnable

from scripts.core.user_manager import UserManager
from scripts.core.session_manager import SessionManager
from scripts.chain.builder import build_chat_chain
from scripts.prompts.system_prompts import WELCOME_PROMPT


class ChatEngine:
    """
    Orquestador principal que maneja toda la lógica de conversación.
    Integra detección de usuarios, gestión de sesiones y la cadena LangChain.
    """

    def __init__(
        self,
        user_manager: UserManager,
        session_manager: SessionManager,
    ):
        """
        Inicializa el motor de chat.

        Args:
            user_manager: Gestor de usuarios
            session_manager: Gestor de sesiones
        """
        self.user_manager = user_manager
        self.session_manager = session_manager
        self.chain = build_chat_chain()

    def process_message(self, user_message: str) -> str:
        """
        Procesa un mensaje del usuario y devuelve la respuesta del asistente.

        El flujo es:
        1. Detectar si el usuario se está identificando
        2. Cargar/crear la sesión del usuario
        3. Invocar la cadena LangChain con el historial
        4. Guardar la respuesta en el historial
        5. Devolver la respuesta

        Args:
            user_message: Mensaje del usuario

        Returns:
            Respuesta del asistente
        """
        # 1. Detectar cambio de usuario
        user_switched = self.user_manager.detect_and_switch_user(user_message)

        # 2. Obtener el ID del usuario actual
        user_id = self.user_manager.get_current_user_id()
        user_name = self.user_manager.get_current_user_name()

        if not user_id:
            return "Por favor, preséntate primero. Dime tu nombre para continuar."

        # 3. Cargar la sesión del usuario (si existe) o crear una nueva
        session = self.session_manager.load_user_session(user_id)
        if not session:
            session = self.session_manager.load_user_session(user_id)

        # 4. Añadir el mensaje del usuario al historial
        self.session_manager.add_user_message(user_message)

        # 5. Obtener el historial para la cadena
        chat_history = self.session_manager.get_chat_history()

        # 6. Invocar la cadena con el historial y el mensaje actual
        response = self.chain.invoke({
            "chat_history": chat_history[:-1],  # Excluir el último mensaje (que acabamos de añadir)
            "input": user_message,
        })

        # 7. Extraer el contenido de la respuesta
        assistant_response = response.content if hasattr(response, 'content') else str(response)

        # 8. Guardar la respuesta en el historial
        self.session_manager.add_assistant_message(assistant_response)

        return assistant_response

    def get_welcome_message(self) -> str:
        """Obtiene el mensaje de bienvenida."""
        return WELCOME_PROMPT

    def get_current_user_name(self) -> Optional[str]:
        """Obtiene el nombre del usuario actual."""
        return self.user_manager.get_current_user_name()

    def get_user_history_summary(self) -> str:
        """
        Obtiene un resumen del historial del usuario actual.

        Returns:
            String con resumen del historial o mensaje si no hay usuario
        """
        if not self.user_manager.is_user_set():
            return "No hay usuario actual establecido."

        session = self.session_manager.get_current_session()
        if not session or not session.messages:
            user_name = self.user_manager.get_current_user_name()
            return f"Es la primera conversación con {user_name}."

        message_count = len(session.messages)
        return f"Tengo {message_count} mensajes en el historial con {session.user_name}."
