import json
import pytest

from app.services.database.connection import (
    postgres_engine,
    mysql_engine,
)

from app.services.database.schema_metadata import (
    build_schema_metadata,
    generate_schema_context,
)


@pytest.mark.parametrize(
    "engine, expected_dialect",
    [
        (postgres_engine, "postgresql"),
        (mysql_engine, "mysql"),
    ],
    ids=["postgresql", "mysql"],
)
def test_metadata_structure(engine, expected_dialect):
    metadata = build_schema_metadata(engine)

    assert metadata["database"] == expected_dialect
    assert metadata["summary"]["table_count"] >= 2
    assert metadata["summary"]["relationship_count"] >= 1
    assert "employees" in [
        table["table_name"] for table in metadata["tables"]
    ]


@pytest.mark.parametrize(
    "engine",
    [postgres_engine, mysql_engine],
    ids=["postgresql", "mysql"],
)
def test_metadata_json_serialization(engine):
    metadata = build_schema_metadata(engine)

    serialized = json.dumps(metadata)

    assert isinstance(serialized, str)
    assert "employees" in serialized
    assert "departments" in serialized


@pytest.mark.parametrize(
    "engine",
    [postgres_engine, mysql_engine],
    ids=["postgresql", "mysql"],
)
def test_ai_schema_context(engine):
    context = generate_schema_context(engine)

    assert isinstance(context, str)
    assert "employees" in context
    assert "department_id" in context
    assert "relationships" in context
