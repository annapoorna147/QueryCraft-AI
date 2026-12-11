from typing import Any

from sqlalchemy import inspect
from sqlalchemy.engine import Engine


def extract_schema(engine: Engine) -> dict[str, Any]:
    """
    Automatically extract database schema metadata.

    Supports PostgreSQL and MySQL through SQLAlchemy inspection.
    """

    inspector = inspect(engine)

    schema = {
        "database": engine.dialect.name,
        "database_version": engine.dialect.server_version_info,
        "default_schema": inspector.default_schema_name,
        "tables": [],
        "views": [],
    }

    table_names = inspector.get_table_names()
    view_names = inspector.get_view_names()

    for table_name in table_names:
        columns = inspector.get_columns(table_name)
        primary_key = inspector.get_pk_constraint(table_name)
        foreign_keys = inspector.get_foreign_keys(table_name)

        table_metadata = {
            "table_name": table_name,
            "columns": [],
            "primary_key": primary_key.get("constrained_columns", []) or [],
            "foreign_keys": [],
        }

        for column in columns:
            table_metadata["columns"].append({
                "name": column["name"],
                "data_type": str(column["type"]),
                "nullable": column["nullable"],
                "default": (
                    str(column["default"])
                    if column.get("default") is not None
                    else None
                ),
                "autoincrement": column.get("autoincrement"),
            })

        for foreign_key in foreign_keys:
            table_metadata["foreign_keys"].append({
                "constrained_columns": (
                    foreign_key.get("constrained_columns") or []
                ),
                "referred_table": foreign_key.get("referred_table"),
                "referred_columns": (
                    foreign_key.get("referred_columns") or []
                ),
                "referred_schema": foreign_key.get("referred_schema"),
            })

        schema["tables"].append(table_metadata)

    for view_name in view_names:
        schema["views"].append({
            "view_name": view_name,
            "columns": [
                {
                    "name": column["name"],
                    "data_type": str(column["type"]),
                }
                for column in inspector.get_columns(view_name)
            ],
        })

    return schema


def extract_relationships(schema: dict[str, Any]) -> list[dict[str, Any]]:
    """Extract table relationships from foreign-key metadata."""

    relationships = []

    for table in schema["tables"]:
        for foreign_key in table["foreign_keys"]:
            relationships.append({
                "from_table": table["table_name"],
                "from_columns": foreign_key["constrained_columns"],
                "to_table": foreign_key["referred_table"],
                "to_columns": foreign_key["referred_columns"],
            })

    return relationships
