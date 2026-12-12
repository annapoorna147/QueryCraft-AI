from app.services.sql.sql_executor import execute_sql
from app.services.database.connection import (
    postgres_engine,
    mysql_engine,
)


DATABASES = {
    "postgresql": postgres_engine,
    "mysql": mysql_engine,
}

QUERY = """
SELECT name, salary
FROM employees
WHERE salary > 60000
ORDER BY salary DESC
"""


def main():
    for database_type, engine in DATABASES.items():
        print(f"\nTesting {database_type.upper()} execution...")

        result = execute_sql(
            sql=QUERY,
            database_type=database_type,
            engine=engine,
        )

        print("Columns:", result["columns"])
        print("Rows:", result["rows"])
        print("Row count:", result["row_count"])
        print("Execution time:", result["execution_time_ms"], "ms")

        assert result["status"] == "success"
        assert result["row_count"] == 3
        assert result["rows"][0]["name"] == "Diya"

        print(f"{database_type.upper()} EXECUTION PASSED")

        try:
            execute_sql(
                sql="DELETE FROM employees",
                database_type=database_type,
                engine=engine,
            )
        except ValueError:
            print("Unsafe query rejection PASSED")
        else:
            raise AssertionError("Unsafe DELETE query was not rejected.")


if __name__ == "__main__":
    main()
