"""
Tests para los parsers.
"""

import pytest
from scripts.parsers.user_detector import detect_user_from_message


class TestUserDetection:
    """Tests para la detección de usuarios."""

    def test_detect_soy_pattern(self):
        """Detecta patrón 'Soy X'."""
        message = "Soy María"
        assert detect_user_from_message(message) == "Maria"

    def test_detect_me_llamo_pattern(self):
        """Detecta patrón 'Me llamo X'."""
        message = "Me llamo Juan"
        assert detect_user_from_message(message) == "Juan"

    def test_detect_with_accents(self):
        """Detecta nombres con acentos."""
        message = "Soy José"
        assert detect_user_from_message(message) == "Jose"

    def test_detect_with_multiple_words(self):
        """Detecta nombres compuestos."""
        message = "Me llamo Juan Carlos"
        assert detect_user_from_message(message) == "Juan carlos"

    def test_no_detection(self):
        """No detecta si no hay patrón."""
        message = "Hola, ¿cómo estás?"
        assert detect_user_from_message(message) is None

    def test_case_insensitive(self):
        """Detección insensible a mayúsculas."""
        message = "SOY PACO"
        assert detect_user_from_message(message) == "Paco"

    def test_english_pattern(self):
        """Detecta patrón en inglés."""
        message = "I'm Tom"
        assert detect_user_from_message(message) == "Tom"

    def test_my_name_is_pattern(self):
        """Detecta patrón 'My name is'."""
        message = "My name is Alice"
        assert detect_user_from_message(message) == "Alice"
