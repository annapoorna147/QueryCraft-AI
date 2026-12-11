from typing import Literal

from fastapi import APIRouter, HTTPException

from app.services.database.connection import (
    postgres_engine,
    mysql_engine,
    test_connection,
)

from app.services.database.schema_metadata import (
    build_schema_metadata,
)

router = APIRouter()

DATABASE_ENGINES = {
    "postgresql": postgres_engine,
    "mysql": mysql_engine,
}


@router.get("/database/health")
def database_health():
    databases = {}

    for name, engine in DATABASE_ENGINES.items():
        try:
            connected = test_connection(engine)
            databases[name] = {
                "connected": connected,
                "status": "healthy" if connected else "unavailable",
            }
        except Exception:
            databases[name] = {
                "connected": False,
                "status": "unavailable",
            }

    all_connected = all(
        database["connected"] for database in databases.values()
    )

    return {
        "status": "healthy" if all_connected else "degraded",
        "databases": databases,
    }


@router.get("/schema/{database_type}")
def get_database_schema(
    database_type: Literal["postgresql", "mysql"],
):
    engine = DATABASE_ENGINES[database_type]

    try:
        if not test_connection(engine):
            raise HTTPException(
                status_code=503,
                detail=f"{database_type} database is unavailable",
            )

        return build_schema_metadata(engine)

    except HTTPException:
        raise

    except Exception:
        raise HTTPException(
            status_code=503,
            detail=f"Could not retrieve {database_type} schema",
        )
