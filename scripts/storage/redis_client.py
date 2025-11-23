import redis
from functools import lru_cache
from typing import Optional


@lru_cache(maxsize=1)
def get_redis_client(redis_url: str) -> redis.Redis:
    """
    Retorna un cliente Redis singleton.

    Args:
        redis_url: URL de conexión a Redis

    Returns:
        Cliente Redis configurado
    """
    return redis.from_url(redis_url, decode_responses=True)
