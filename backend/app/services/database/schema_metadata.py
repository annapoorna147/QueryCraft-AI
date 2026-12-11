import json
from typing import Any

from sqlalchemy.engine import Engine

from app.services.database.schema_extractor import (
    extract_schema,
    extract_relationships,
)


def build_schema_metadata(engine: Engine) -> dict[str, Any]:
    """Build normalized, JSON-compatible database metadata."""

    schema = extract_schema(engine)
    relationships = extract_relationships(schema)

    return {
        "database": schema["database"],
        "database_version": (
            list(schema["database_version"])
            if schema["database_version"] is not None
            else None
        ),
        "default_schema": schema["default_schema"],
        "tables": schema["tables"],
        "views": schema["views"],
        "relationships": relationships,
        "summary": {
            "table_count": len(schema["tables"]),
            "view_count": len(schema["views"]),
            "relationship_count": len(relationships),
        },
    }


def generate_schema_context(engine: Engine) -> str:
    """Generate structured schema context for an AI SQL engine."""

    metadata = build_schema_metadata(engine)

    return json.dumps(metadata, indent=2, default=str)
