import pytest

from app.services.database.connection import (
    postgres_engine,
    mysql_engine,
)

from app.services.database.schema_extractor import (
    extract_schema,
    extract_relationships,
)


@pytest.mark.parametrize(
    "engine",
    [postgres_engine, mysql_engine],
    ids=["postgresql", "mysql"],
)
def test_tables_discovered(engine):
    schema = extract_schema(engine)

    table_names = {
        table["table_name"] for table in schema["tables"]
    }

    assert "employees" in table_names
    assert "departments" in table_names


@pytest.mark.parametrize(
    "engine",
    [postgres_engine, mysql_engine],
    ids=["postgresql", "mysql"],
)
def test_employee_columns_discovered(engine):
    schema = extract_schema(engine)

    employees = next(
        table for table in schema["tables"]
        if table["table_name"] == "employees"
    )

    column_names = {
        column["name"] for column in employees["columns"]
    }

    assert {"id", "name", "department_id", "salary"} <= column_names


@pytest.mark.parametrize(
    "engine",
    [postgres_engine, mysql_engine],
    ids=["postgresql", "mysql"],
)
def test_primary_keys_discovered(engine):
    schema = extract_schema(engine)

    employees = next(
        table for table in schema["tables"]
        if table["table_name"] == "employees"
    )

    assert employees["primary_key"] == ["id"]


@pytest.mark.parametrize(
    "engine",
    [postgres_engine, mysql_engine],
    ids=["postgresql", "mysql"],
)
def test_foreign_key_relationship_discovered(engine):
    schema = extract_schema(engine)
    relationships = extract_relationships(schema)

    assert {
        "from_table": "employees",
        "from_columns": ["department_id"],
        "to_table": "departments",
        "to_columns": ["id"],
    } in relationships


def test_database_dialects():
    assert extract_schema(postgres_engine)["database"] == "postgresql"
    assert extract_schema(mysql_engine)["database"] == "mysql"
