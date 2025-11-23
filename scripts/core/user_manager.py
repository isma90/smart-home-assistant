import hashlib
from typing import Optional

from scripts.parsers.user_detector import detect_user_from_message
from scripts.storage.session_store import SessionStore


class UserManager:
    """
    Gestiona el usuario activo actual y proporciona detección automática
    de cambios de usuario basada en patrones de identificación.
    """

    def __init__(self, session_store: SessionStore):
        """
        Inicializa el gestor de usuarios.

        Args:
            session_store: Store para cargar/guardar sesiones
        """
        self.session_store = session_store
        self.current_user_id: Optional[str] = None
        self.current_user_name: Optional[str] = None

    def detect_and_switch_user(self, message: str) -> bool:
        """
        Detecta si el mensaje contiene una identificación de usuario.
        Si la detecta, cambia al usuario correspondiente.

        Args:
            message: Mensaje a analizar

        Returns:
            True si se detectó un nuevo usuario, False en caso contrario
        """
        detected_name = detect_user_from_message(message)

        if detected_name:
            self.set_current_user(detected_name)
            return True

        return False

    def set_current_user(self, user_name: str) -> None:
        """
        Establece el usuario actual.

        Args:
            user_name: Nombre del usuario
        """
        # Generar ID consistente basado en el nombre
        user_id = self._generate_user_id(user_name)

        # Cargar sesión existente o crear una nueva
        session = self.session_store.load_session(user_id)
        if not session:
            session = self.session_store.create_session(user_id, user_name)

        self.current_user_id = user_id
        self.current_user_name = user_name

    def get_current_user_id(self) -> Optional[str]:
        """Obtiene el ID del usuario actual."""
        return self.current_user_id

    def get_current_user_name(self) -> Optional[str]:
        """Obtiene el nombre del usuario actual."""
        return self.current_user_name

    def is_user_set(self) -> bool:
        """Verifica si hay un usuario actual establecido."""
        return self.current_user_id is not None

    def _generate_user_id(self, user_name: str) -> str:
        """
        Genera un ID consistente para un usuario basado en su nombre.

        Args:
            user_name: Nombre del usuario

        Returns:
            ID único del usuario (hash del nombre en minúsculas)
        """
        normalized_name = user_name.lower().strip()
        return hashlib.md5(normalized_name.encode()).hexdigest()[:12]
