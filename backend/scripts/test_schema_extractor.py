import json

from app.services.database.connection import (
    postgres_engine,
    mysql_engine,
)

from app.services.database.schema_extractor import (
    extract_schema,
    extract_relationships,
)


def test_database(engine, name):
    print(f"\n{'=' * 50}")
    print(f"{name} SCHEMA")
    print(f"{'=' * 50}")

    schema = extract_schema(engine)
    relationships = extract_relationships(schema)

    print(json.dumps(schema, indent=2, default=str))

    print("\nDISCOVERED RELATIONSHIPS:")
    print(json.dumps(relationships, indent=2))

    assert len(schema["tables"]) >= 2
    assert any(
        table["table_name"] == "employees"
        for table in schema["tables"]
    )
    assert any(
        table["table_name"] == "departments"
        for table in schema["tables"]
    )

    assert len(relationships) >= 1

    print(f"\n{name}: SCHEMA EXTRACTION PASSED")


if __name__ == "__main__":
    test_database(postgres_engine, "POSTGRESQL")
    test_database(mysql_engine, "MYSQL")
