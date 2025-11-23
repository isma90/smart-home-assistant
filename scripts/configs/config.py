from __future__ import annotations

import os
from dataclasses import dataclass
from functools import lru_cache
from pathlib import Path
from typing import Optional

from dotenv import load_dotenv

# Load environment variables
load_dotenv()

# Base project directory
PROJECT_ROOT = Path(__file__).resolve().parents[2]


@dataclass(frozen=True)
class Settings:
    """Configuración de la aplicación."""
    openai_api_key: str
    redis_url: str
    model_name: str = "gpt-4o-mini"
    temperature: float = 0.7
    max_tokens: int = 1024
    langfuse_public_key: Optional[str] = None
    langfuse_secret_key: Optional[str] = None

    @classmethod
    def from_env(cls) -> "Settings":
        """Crea Settings desde variables de entorno."""
        api_key = os.getenv("OPENAI_API_KEY")
        if not api_key:
            raise RuntimeError(
                "OPENAI_API_KEY no está configurada. Añádela en tu archivo .env."
            )

        redis_url = os.getenv("REDIS_URL", "redis://localhost:6379")

        model_name = os.getenv("MODEL_NAME", cls.model_name)

        temperature_value = os.getenv("MODEL_TEMPERATURE", str(cls.temperature))
        try:
            temperature = float(temperature_value)
        except ValueError as exc:
            raise ValueError(
                f"MODEL_TEMPERATURE debe ser un número, se recibió '{temperature_value}'."
            ) from exc

        max_tokens_value = os.getenv("MAX_TOKENS", str(cls.max_tokens))
        try:
            max_tokens = int(max_tokens_value)
        except ValueError as exc:
            raise ValueError(
                f"MAX_TOKENS debe ser un entero, se recibió '{max_tokens_value}'."
            ) from exc

        langfuse_public_key = os.getenv("LANGFUSE_PUBLIC_KEY")
        langfuse_secret_key = os.getenv("LANGFUSE_SECRET_KEY")

        return cls(
            openai_api_key=api_key,
            redis_url=redis_url,
            model_name=model_name,
            temperature=temperature,
            max_tokens=max_tokens,
            langfuse_public_key=langfuse_public_key,
            langfuse_secret_key=langfuse_secret_key,
        )


@lru_cache(maxsize=1)
def get_settings() -> Settings:
    """Devuelve la configuración cargada desde variables de entorno (con cache)."""
    return Settings.from_env()
