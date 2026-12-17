"""Arranque del worker RQ."""
import logging
import sys
import time

import redis
from rq import Queue, Worker

from app.core.config import settings

logging.basicConfig(level=logging.INFO, format="%(asctime)s [%(levelname)s] %(name)s: %(message)s")
logger = logging.getLogger("worker")


def wait_for_redis(retries: int = 30, delay: int = 2) -> redis.Redis:
    for i in range(1, retries + 1):
        try:
            conn = redis.Redis(
                host=settings.REDIS_HOST, port=settings.REDIS_PORT,
                db=settings.REDIS_DB, password=settings.REDIS_PASSWORD or None,
            )
            conn.ping()
            logger.info("Redis conectado en %s:%s", settings.REDIS_HOST, settings.REDIS_PORT)
            return conn
        except redis.RedisError as exc:
            logger.warning("Redis no disponible (%s/%s): %s", i, retries, exc)
            time.sleep(delay)
    logger.error("No se pudo conectar a Redis")
    sys.exit(1)


def main() -> None:
    conn = wait_for_redis()
    q = Queue("default", connection=conn)
    worker = Worker([q], connection=conn, name="tu-worker")
    logger.info("Worker iniciado, escuchando cola 'default'")
    worker.work(with_scheduler=False)


if __name__ == "__main__":
    main()
