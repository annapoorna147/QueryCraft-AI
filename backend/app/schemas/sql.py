from typing import Literal

from pydantic import BaseModel, Field


class SQLGenerationRequest(BaseModel):
    question: str = Field(min_length=3, max_length=2000)
    database_type: Literal["postgresql", "mysql"]


class SQLGenerationResponse(BaseModel):
    question: str
    database_type: str
    generated_sql: str
    status: str


class SQLExecutionRequest(BaseModel):
    sql: str = Field(min_length=1, max_length=10000)
    database_type: Literal["postgresql", "mysql"]


class SQLExecutionResponse(BaseModel):
    database_type: str
    columns: list[str]
    rows: list[dict]
    row_count: int
    truncated: bool
    execution_time_ms: float
    status: str
