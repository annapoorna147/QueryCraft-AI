from fastapi import APIRouter, HTTPException

from app.schemas.sql import (
    SQLGenerationRequest,
    SQLGenerationResponse,
    SQLExecutionRequest,
    SQLExecutionResponse,
)
from app.services.ai.sql_generator import generate_sql
from app.services.database.connection import (
    DATABASE_ENGINES,
    READONLY_DATABASE_ENGINES,
)
from app.services.database.schema_metadata import generate_schema_context
from app.services.sql.sql_executor import execute_sql

router = APIRouter()


@router.post("/sql/generate", response_model=SQLGenerationResponse)
def generate_sql_endpoint(request: SQLGenerationRequest):
    engine = DATABASE_ENGINES[request.database_type]

    try:
        schema_context = generate_schema_context(engine)
        generated_query = generate_sql(
            question=request.question,
            database_type=request.database_type,
            schema_context=schema_context,
        )

        return SQLGenerationResponse(
            question=request.question,
            database_type=request.database_type,
            generated_sql=generated_query,
            status="success",
        )

    except ValueError as exc:
        raise HTTPException(status_code=400, detail=str(exc)) from exc
    except Exception:
        raise HTTPException(
            status_code=502,
            detail="SQL generation failed. Check database connectivity and AI service configuration.",
        )


@router.post("/sql/execute", response_model=SQLExecutionResponse)
def execute_sql_endpoint(request: SQLExecutionRequest):
    engine = READONLY_DATABASE_ENGINES[request.database_type]

    try:
        result = execute_sql(
            sql=request.sql,
            database_type=request.database_type,
            engine=engine,
        )

        return SQLExecutionResponse(
            database_type=request.database_type,
            **result,
        )

    except ValueError as exc:
        raise HTTPException(status_code=400, detail=str(exc)) from exc
    except Exception:
        raise HTTPException(
            status_code=500,
            detail="SQL execution failed. Check the query and database connectivity.",
        )
