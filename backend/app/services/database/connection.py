
import os
from pathlib import Path

from dotenv import load_dotenv
from sqlalchemy import create_engine, text
from sqlalchemy.engine import URL, Engine


# Load database credentials from the project root.
PROJECT_ROOT = Path(__file__).resolve().parents[4]
ENV_FILE = PROJECT_ROOT / ".env.docker"

load_dotenv(ENV_FILE)


def get_required_env(name: str) -> str:
    value = os.getenv(name)
    if not value:
        raise RuntimeError(f"Missing required environment variable: {name}")
    return value


# PostgreSQL connection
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


# MySQL connection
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


def test_connection(engine: Engine) -> bool:
    """Test a database connection using a simple SQL query."""
    with engine.connect() as connection:
        result = connection.execute(text("SELECT 1"))
        return result.scalar_one() == 1
