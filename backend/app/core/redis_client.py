"""Cliente Redis compartido y cola RQ."""
import redis
from rq import Queue

from app.core.config import settings

_redis_conn = redis.Redis(
    host=settings.REDIS_HOST,
    port=settings.REDIS_PORT,
    db=settings.REDIS_DB,
    password=settings.REDIS_PASSWORD or None,
    decode_responses=True,
)


def get_redis() -> redis.Redis:
    return _redis_conn


def get_queue(name: str = "default") -> Queue:
    return Queue(name, connection=_redis_conn)
