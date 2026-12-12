import time
from decimal import Decimal
from datetime import date, datetime, time as datetime_time

from sqlalchemy import text
from sqlalchemy.engine import Engine

from app.services.sql.sql_validator import validate_sql


MAX_ROWS = 100
QUERY_TIMEOUT_MS = 5000


def serialize_value(value):
    """Convert database values into JSON-compatible values."""

    if isinstance(value, Decimal):
        return float(value)

    if isinstance(value, (datetime, date, datetime_time)):
        return value.isoformat()

    if isinstance(value, bytes):
        return value.decode("utf-8", errors="replace")

    return value


def execute_sql(
    sql: str,
    database_type: str,
    engine: Engine,
) -> dict:
    """Validate and execute one read-only SQL query."""

    validated_sql = validate_sql(sql, database_type)

    if database_type not in {"postgresql", "mysql"}:
        raise ValueError("Unsupported database type.")

    start_time = time.perf_counter()

    with engine.connect() as connection:
        try:
            if database_type == "postgresql":
                with connection.begin():
                    connection.exec_driver_sql(
                        "SET TRANSACTION READ ONLY"
                    )

                    connection.exec_driver_sql(
                        f"SET LOCAL statement_timeout = {QUERY_TIMEOUT_MS}"
                    )

                    result = connection.execute(text(validated_sql))

                    columns = list(result.keys())
                    rows = result.fetchmany(MAX_ROWS + 1)

            else:
                connection.exec_driver_sql(
                    "SET TRANSACTION READ ONLY"
                )

                connection.exec_driver_sql(
                    f"SET SESSION MAX_EXECUTION_TIME = {QUERY_TIMEOUT_MS}"
                )

                try:
                    result = connection.execute(text(validated_sql))

                    columns = list(result.keys())
                    rows = result.fetchmany(MAX_ROWS + 1)

                finally:
                    connection.exec_driver_sql(
                        "SET SESSION MAX_EXECUTION_TIME = 0"
                    )

            truncated = len(rows) > MAX_ROWS
            rows = rows[:MAX_ROWS]

            records = [
                {
                    column: serialize_value(value)
                    for column, value in zip(columns, row)
                }
                for row in rows
            ]

            elapsed_ms = round(
                (time.perf_counter() - start_time) * 1000,
                2,
            )

            return {
                "columns": columns,
                "rows": records,
                "row_count": len(records),
                "truncated": truncated,
                "execution_time_ms": elapsed_ms,
                "status": "success",
            }

        except Exception:
            raise
