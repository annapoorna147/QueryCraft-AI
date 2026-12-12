import os
from pathlib import Path

from dotenv import load_dotenv
from sqlalchemy import create_engine, text
from sqlalchemy.engine import URL, Engine

PROJECT_ROOT = Path(__file__).resolve().parents[4]
ENV_FILE = PROJECT_ROOT / ".env.docker"
load_dotenv(ENV_FILE, override=True)


def get_required_env(name: str) -> str:
    value = os.getenv(name)
    if not value:
        raise RuntimeError(
            f"Missing required environment variable: {name}"
        )
    return value


# Existing application engines
postgres_url = URL.create(
    drivername="postgresql+psycopg",
    username="qc_user",
    password=get_required_env("POSTGRES_PASSWORD"),
    host="127.0.0.1",
    port=5432,
    database="querycraft_db",
)

postgres_engine = create_engine(
    postgres_url,
    pool_pre_ping=True,
)

mysql_url = URL.create(
    drivername="mysql+pymysql",
    username="qc_user",
    password=get_required_env("MYSQL_PASSWORD"),
    host="127.0.0.1",
    port=3306,
    database="querycraft_db",
)

mysql_engine = create_engine(
    mysql_url,
    pool_pre_ping=True,
)


# Dedicated read-only engines for SQL execution
postgres_readonly_url = URL.create(
    drivername="postgresql+psycopg",
    username="qc_readonly",
    password=get_required_env("POSTGRES_READONLY_PASSWORD"),
    host="127.0.0.1",
    port=5432,
    database="querycraft_db",
)

postgres_readonly_engine = create_engine(
    postgres_readonly_url,
    pool_pre_ping=True,
)

mysql_readonly_url = URL.create(
    drivername="mysql+pymysql",
    username="qc_readonly",
    password=get_required_env("MYSQL_READONLY_PASSWORD"),
    host="127.0.0.1",
    port=3306,
    database="querycraft_db",
)

mysql_readonly_engine = create_engine(
    mysql_readonly_url,
    pool_pre_ping=True,
)


DATABASE_ENGINES = {
    "postgresql": postgres_engine,
    "mysql": mysql_engine,
}

READONLY_DATABASE_ENGINES = {
    "postgresql": postgres_readonly_engine,
    "mysql": mysql_readonly_engine,
}


def test_connection(engine: Engine) -> bool:
    with engine.connect() as connection:
        result = connection.execute(text("SELECT 1"))
        return result.scalar_one() == 1
