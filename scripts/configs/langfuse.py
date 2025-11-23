"""
Configuración de Langfuse para observabilidad (opcional).
"""

import os
from typing import Optional


def build_langfuse_callback() -> Optional[object]:
    """
    Construye un callback de Langfuse si está configurado.

    Retorna None si no están configuradas las credenciales de Langfuse.

    Returns:
        Callback de Langfuse o None
    """
    public_key = os.getenv("LANGFUSE_PUBLIC_KEY")
    secret_key = os.getenv("LANGFUSE_SECRET_KEY")

    if not public_key or not secret_key:
        return None

    try:
        from langfuse.callback import CallbackHandler

        return CallbackHandler(
            public_key=public_key,
            secret_key=secret_key,
        )
    except ImportError:
        # Langfuse no está instalado, retornar None
        return None
