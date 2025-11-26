import re
from typing import ClassVar, Optional
from langchain_core.output_parsers import BaseOutputParser


class UserIdentificationParser(BaseOutputParser[Optional[str]]):
    """
    Parser que detecta si un usuario se identifica en su mensaje.
    Busca patrones como "Soy X", "Me llamo Y", "Soy María", etc.
    """

    # Patrones regex para detectar identificación de usuario
    PATTERNS: ClassVar[list[str]] = [
        r"(?:soy|me llamo|llámame|mi nombre es)\s+([A-ZÁÉÍÓÚa-záéíóú]+(?:\s+[A-ZÁÉÍÓÚa-záéíóú]+)*)",
        r"(?:i'm|my name is|call me)\s+([A-Za-z]+(?:\s+[A-Za-z]+)*)",
    ]

    def parse(self, text: str) -> Optional[str]:
        """
        Intenta extraer el nombre de usuario del texto.

        Args:
            text: Texto de entrada

        Returns:
            Nombre del usuario si se detecta, None en caso contrario
        """
        text_lower = text.lower()

        for pattern in self.PATTERNS:
            match = re.search(pattern, text, re.IGNORECASE)
            if match:
                # Extraer el nombre y normalizarlo
                name = match.group(1).strip()
                return name.capitalize()

        return None

    @property
    def _type(self) -> str:
        return "user_identification"


def detect_user_from_message(message: str) -> Optional[str]:
    """
    Función auxiliar para detectar usuario en un mensaje.

    Args:
        message: Mensaje del usuario

    Returns:
        Nombre del usuario detectado o None
    """
    parser = UserIdentificationParser()
    return parser.parse(message)
