from app.services.ai.gemini_service import generate_text
from app.services.sql.sql_validator import validate_sql


SUPPORTED_DATABASES = {"postgresql", "mysql"}


def generate_sql(
    question: str,
    database_type: str,
    schema_context: str,
) -> str:
    """Generate and validate SQL using Gemini and database schema."""

    if not question or not question.strip():
        raise ValueError("Question cannot be empty.")

    if database_type not in SUPPORTED_DATABASES:
        raise ValueError("Unsupported database type.")

    if not schema_context or not schema_context.strip():
        raise ValueError("Database schema context cannot be empty.")

    prompt = f"""
You are QueryCraft AI, an expert database SQL engineer.

Your task is to convert the user's natural-language question
into one accurate SQL query.

DATABASE DIALECT:
{database_type}

DATABASE SCHEMA:
{schema_context}

USER QUESTION:
{question.strip()}

STRICT RULES:
1. Generate SQL only. Do not include explanations.
2. Generate exactly one SQL statement.
3. Only generate read-only SELECT queries.
4. Use only tables and columns present in the supplied schema.
5. Use the correct syntax for the specified database dialect.
6. Use appropriate JOIN conditions based on foreign-key relationships.
7. Never generate INSERT, UPDATE, DELETE, DROP, ALTER, or CREATE.
8. Do not use dangerous or unnecessary database functions.
9. Do not invent table names or column names.
10. Do not wrap the SQL in Markdown code fences.

Return only the SQL query.
"""

    generated_query = generate_text(prompt).strip()

    # Remove Markdown code fences if the model returns them.
    if generated_query.startswith("```"):
        lines = generated_query.splitlines()
        if lines and lines[0].startswith("```"):
            lines = lines[1:]
        if lines and lines[-1].strip() == "```":
            lines = lines[:-1]
        generated_query = "\n".join(lines).strip()

    validated_query = validate_sql(
        generated_query,
        database_type,
    )

    return validated_query
