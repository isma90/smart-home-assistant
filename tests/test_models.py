"""
Tests para los modelos de datos.
"""

import pytest
from scripts.models.schemas import Message, User, Session
from scripts.models.enums import MessageRole
from datetime import datetime


class TestMessage:
    """Tests para el modelo Message."""

    def test_message_creation(self):
        """Crea un mensaje correctamente."""
        msg = Message(role=MessageRole.USER, content="Hola")
        assert msg.role == MessageRole.USER
        assert msg.content == "Hola"
        assert isinstance(msg.timestamp, datetime)

    def test_message_with_assistant_role(self):
        """Crea mensaje de asistente."""
        msg = Message(role=MessageRole.ASSISTANT, content="Hola, ¿qué tal?")
        assert msg.role == MessageRole.ASSISTANT


class TestUser:
    """Tests para el modelo User."""

    def test_user_creation(self):
        """Crea un usuario correctamente."""
        user = User(id="user123", name="María")
        assert user.id == "user123"
        assert user.name == "María"
        assert isinstance(user.created_at, datetime)
        assert user.last_interaction is None

    def test_user_with_interaction(self):
        """Crea usuario con fecha de interacción."""
        now = datetime.now()
        user = User(id="user456", name="Juan", last_interaction=now)
        assert user.last_interaction == now


class TestSession:
    """Tests para el modelo Session."""

    def test_session_creation(self):
        """Crea una sesión vacía."""
        session = Session(user_id="user123", user_name="María")
        assert session.user_id == "user123"
        assert session.user_name == "María"
        assert session.messages == []

    def test_add_message_to_session(self):
        """Añade mensajes a una sesión."""
        session = Session(user_id="user123", user_name="María")
        session.add_message(MessageRole.USER, "Hola")
        session.add_message(MessageRole.ASSISTANT, "Hola, María")

        assert len(session.messages) == 2
        assert session.messages[0].role == MessageRole.USER
        assert session.messages[0].content == "Hola"
        assert session.messages[1].role == MessageRole.ASSISTANT

    def test_session_updated_at_changes(self):
        """Verifica que updated_at se actualiza."""
        session = Session(user_id="user123", user_name="María")
        initial_time = session.updated_at
        session.add_message(MessageRole.USER, "Mensaje")
        assert session.updated_at > initial_time
