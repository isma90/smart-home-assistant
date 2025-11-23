"""
Tests para el UserManager.
"""

import pytest
from unittest.mock import Mock, MagicMock

from scripts.core.user_manager import UserManager


class TestUserManager:
    """Tests para la gestión de usuarios."""

    @pytest.fixture
    def mock_session_store(self):
        """Mock del SessionStore."""
        store = Mock()
        store.load_session.return_value = None
        store.create_session.return_value = Mock()
        return store

    @pytest.fixture
    def user_manager(self, mock_session_store):
        """Instancia del UserManager con mock."""
        return UserManager(mock_session_store)

    def test_user_manager_creation(self, user_manager):
        """Crea un UserManager correctamente."""
        assert user_manager.current_user_id is None
        assert user_manager.current_user_name is None

    def test_detect_user_soy_pattern(self, user_manager):
        """Detecta usuario con patrón 'Soy'."""
        message = "Hola, soy María"
        detected = user_manager.detect_and_switch_user(message)
        assert detected is True
        assert user_manager.get_current_user_name() == "Maria"

    def test_no_user_detection(self, user_manager):
        """No detecta usuario si no hay patrón."""
        message = "Hola, ¿cómo estás?"
        detected = user_manager.detect_and_switch_user(message)
        assert detected is False
        assert user_manager.get_current_user_id() is None

    def test_set_current_user(self, user_manager, mock_session_store):
        """Establece el usuario actual."""
        user_manager.set_current_user("Juan")
        assert user_manager.get_current_user_name() == "Juan"
        assert user_manager.get_current_user_id() is not None

    def test_is_user_set(self, user_manager):
        """Verifica si está establecido un usuario."""
        assert user_manager.is_user_set() is False
        user_manager.set_current_user("María")
        assert user_manager.is_user_set() is True

    def test_user_id_consistency(self, user_manager):
        """Verifica que el mismo nombre genera el mismo ID."""
        user_manager.set_current_user("María")
        first_id = user_manager.get_current_user_id()

        user_manager.set_current_user("María")
        second_id = user_manager.get_current_user_id()

        assert first_id == second_id

    def test_different_users_different_ids(self, user_manager):
        """Usuarios diferentes tienen IDs diferentes."""
        user_manager.set_current_user("María")
        maria_id = user_manager.get_current_user_id()

        user_manager.set_current_user("Juan")
        juan_id = user_manager.get_current_user_id()

        assert maria_id != juan_id
