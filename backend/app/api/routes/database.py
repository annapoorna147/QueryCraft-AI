from fastapi import APIRouter

from app.services.database.connection import (
    postgres_engine,
    mysql_engine,
    test_connection,
)

router = APIRouter()


@router.get("/database/health")
def database_health():
    databases = {}

    for name, engine in [
        ("postgresql", postgres_engine),
        ("mysql", mysql_engine),
    ]:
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
