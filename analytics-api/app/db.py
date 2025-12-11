# app/db.py
from psycopg2.pool import SimpleConnectionPool
from typing import Optional
from .config import settings
from .utils.logger import logger

_pool: Optional[SimpleConnectionPool] = None


def init_pool(minconn: int = 1, maxconn: int = 10) -> None:
    global _pool
    if _pool is not None:
        return

    logger.info(
        f"Initializing Postgres connection pool to {settings.pg_host}:{settings.pg_port}/{settings.pg_db}"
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
