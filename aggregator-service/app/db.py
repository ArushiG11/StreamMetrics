# app/db.py
import time
from typing import Optional

from psycopg2 import OperationalError
from psycopg2.pool import SimpleConnectionPool

from .config import settings
from .utils.logger import logger

_pool: Optional[SimpleConnectionPool] = None


def init_pool(minconn: int = 1, maxconn: int = 10, retries: int = 10, delay: float = 3.0) -> None:
    """
    Initialize a Postgres connection pool with retries.

    This handles the case where the DB container is up but not yet
    ready to accept TCP connections.
    """
    global _pool
    if _pool is not None:
        return

    attempt = 0
    while attempt < retries:
        attempt += 1
        try:
            logger.info(
                f"Initializing Postgres connection pool to "
                f"{settings.pg_host}:{settings.pg_port}/{settings.pg_db} (attempt {attempt}/{retries})"
            )
            _pool = SimpleConnectionPool(
                minconn=minconn,
                maxconn=maxconn,
                dbname=settings.pg_db,
                user=settings.pg_user,
                password=settings.pg_password,
                host=settings.pg_host,
                port=settings.pg_port,
            )
            logger.info("Postgres connection pool initialized successfully")
            return
        except OperationalError as e:
            logger.error(f"Failed to connect to Postgres: {e}")
            if attempt >= retries:
                logger.error("Exceeded maximum retries for Postgres connection, giving up.")
                raise
            logger.info(f"Waiting {delay} seconds before retrying...")
            time.sleep(delay)


def get_conn():
    global _pool
    if _pool is None:
        init_pool()
    assert _pool is not None
    return _pool.getconn()


def put_conn(conn) -> None:
    global _pool
    if _pool is None:
        conn.close()
        return
    _pool.putconn(conn)


def close_pool() -> None:
    global _pool
    if _pool is not None:
        _pool.closeall()
        _pool = None
        logger.info("Closed Postgres connection pool")
