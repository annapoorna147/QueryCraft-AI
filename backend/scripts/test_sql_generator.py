from app.services.ai.sql_generator import generate_sql
from app.services.database.connection import (
    postgres_engine,
    mysql_engine,
)
from app.services.database.schema_metadata import (
    generate_schema_context,
)


QUESTION = "Show the names and salaries of all employees earning more than 60000, ordered by salary from highest to lowest."

DATABASES = {
    "postgresql": postgres_engine,
    "mysql": mysql_engine,
}


def main():
    for database_type, engine in DATABASES.items():
        print(f"\nTesting {database_type.upper()} SQL generation...")
        schema_context = generate_schema_context(engine)

        query = generate_sql(
            question=QUESTION,
            database_type=database_type,
            schema_context=schema_context,
        )

        print("\nGenerated SQL:")
        print(query)
        print(f"\n{database_type.upper()} SQL GENERATION PASSED")


if __name__ == "__main__":
    main()
