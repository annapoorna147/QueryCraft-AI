from sqlalchemy import text

from app.services.database.connection import (
    postgres_engine,
    mysql_engine,
)


def verify_database(engine, name):
    print(f"\n{name} — Employee records")

    with engine.connect() as connection:
        rows = connection.execute(text("""
            SELECT
                e.id,
                e.name,
                d.name AS department,
                e.salary
            FROM employees e
            JOIN departments d
                ON e.department_id = d.id
            ORDER BY e.id
        """)).mappings().all()

        for row in rows:
            print(
                f"{row['id']} | {row['name']} | "
                f"{row['department']} | {row['salary']}"
            )

        assert len(rows) == 4, f"Expected 4 employees, found {len(rows)}"

    print(f"{name}: Verification passed!")


if __name__ == "__main__":
    verify_database(postgres_engine, "PostgreSQL")
    verify_database(mysql_engine, "MySQL")
