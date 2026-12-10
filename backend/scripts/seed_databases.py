from sqlalchemy import text

from app.services.database.connection import (
    postgres_engine,
    mysql_engine,
)

SAMPLE_DEPARTMENTS = [
    {"id": 1, "name": "Engineering"},
    {"id": 2, "name": "Human Resources"},
    {"id": 3, "name": "Finance"},
]

SAMPLE_EMPLOYEES = [
    {"id": 101, "name": "Aarav", "department_id": 1, "salary": 75000},
    {"id": 102, "name": "Diya", "department_id": 1, "salary": 82000},
    {"id": 103, "name": "Rohan", "department_id": 2, "salary": 55000},
    {"id": 104, "name": "Meera", "department_id": 3, "salary": 68000},
]


def seed_database(engine, database_name):
    with engine.begin() as connection:
        connection.execute(text("""
            CREATE TABLE IF NOT EXISTS departments (
                id INTEGER PRIMARY KEY,
                name VARCHAR(100) NOT NULL UNIQUE
            )
        """))

        connection.execute(text("""
            CREATE TABLE IF NOT EXISTS employees (
                id INTEGER PRIMARY KEY,
                name VARCHAR(100) NOT NULL,
                department_id INTEGER NOT NULL,
                salary NUMERIC(12, 2) NOT NULL,
                FOREIGN KEY (department_id) REFERENCES departments(id)
            )
        """))

        for department in SAMPLE_DEPARTMENTS:
            connection.execute(
                text("""
                    INSERT INTO departments (id, name)
                    SELECT :id, :name
                    WHERE NOT EXISTS (
                        SELECT 1 FROM departments WHERE id = :id
                    )
                """),
                department,
            )

        for employee in SAMPLE_EMPLOYEES:
            connection.execute(
                text("""
                    INSERT INTO employees
                        (id, name, department_id, salary)
                    SELECT
                        :id, :name, :department_id, :salary
                    WHERE NOT EXISTS (
                        SELECT 1 FROM employees WHERE id = :id
                    )
                """),
                employee,
            )

        department_count = connection.execute(
            text("SELECT COUNT(*) FROM departments")
        ).scalar_one()

        employee_count = connection.execute(
            text("SELECT COUNT(*) FROM employees")
        ).scalar_one()

    print(f"{database_name}:")
    print(f"  Departments: {department_count}")
    print(f"  Employees: {employee_count}")


if __name__ == "__main__":
    seed_database(postgres_engine, "PostgreSQL")
    seed_database(mysql_engine, "MySQL")
