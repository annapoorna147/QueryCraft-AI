from sqlalchemy import text

from app.services.database.connection import (
    postgres_engine,
    mysql_engine,
    test_connection as check_database_connection,
)


def test_postgres_connection():
    assert check_database_connection(postgres_engine) is True


def test_mysql_connection():
    assert check_database_connection(mysql_engine) is True


def test_postgres_employee_count():
    with postgres_engine.connect() as connection:
        count = connection.execute(
            text("SELECT COUNT(*) FROM employees")
        ).scalar_one()

    assert count == 4


def test_mysql_employee_count():
    with mysql_engine.connect() as connection:
        count = connection.execute(
            text("SELECT COUNT(*) FROM employees")
        ).scalar_one()

    assert count == 4


def test_postgres_department_count():
    with postgres_engine.connect() as connection:
        count = connection.execute(
            text("SELECT COUNT(*) FROM departments")
        ).scalar_one()

    assert count == 3


def test_mysql_department_count():
    with mysql_engine.connect() as connection:
        count = connection.execute(
            text("SELECT COUNT(*) FROM departments")
        ).scalar_one()

    assert count == 3
