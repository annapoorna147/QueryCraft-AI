import pytest

from app.services.sql.sql_validator import validate_sql


@pytest.mark.parametrize(
    "database_type, query",
    [
        ("postgresql", "SELECT * FROM employees"),
        ("mysql", "SELECT * FROM employees"),
        (
            "postgresql",
            "SELECT name, salary FROM employees WHERE salary > 60000",
        ),
        (
            "mysql",
            "SELECT d.name, COUNT(*) FROM employees e "
            "JOIN departments d ON e.department_id = d.id "
            "GROUP BY d.name",
        ),
        (
            "postgresql",
            "WITH high_paid AS (SELECT * FROM employees "
            "WHERE salary > 60000) SELECT * FROM high_paid",
        ),
    ],
)
def test_valid_select_queries(database_type, query):
    result = validate_sql(query, database_type)

    assert "SELECT" in result.upper()


@pytest.mark.parametrize(
    "query",
    [
        "DELETE FROM employees",
        "UPDATE employees SET salary = 0",
        "INSERT INTO employees VALUES (1, 'Test', 1, 100)",
        "DROP TABLE employees",
        "CREATE TABLE test (id INT)",
        "ALTER TABLE employees ADD COLUMN test INT",
        "TRUNCATE TABLE employees",
        "SELECT * FROM employees; DELETE FROM employees",
        "SELECT pg_sleep(10)",
        "SELECT SLEEP(10)",
        "SELECT * FROM employees INTO OUTFILE '/tmp/data.txt'",
    ],
)
def test_unsafe_queries_are_rejected(query):
    with pytest.raises(ValueError):
        validate_sql(query, "mysql")


def test_empty_query_is_rejected():
    with pytest.raises(ValueError):
        validate_sql("", "postgresql")


def test_unsupported_dialect_is_rejected():
    with pytest.raises(ValueError):
        validate_sql("SELECT * FROM employees", "oracle")


def test_multiple_select_statements_are_rejected():
    with pytest.raises(ValueError):
        validate_sql(
            "SELECT * FROM employees; SELECT * FROM departments",
            "postgresql",
        )
