import sqlglot
from sqlglot import exp


SUPPORTED_DIALECTS = {
    "postgresql": "postgres",
    "mysql": "mysql",
}

ALLOWED_QUERY_TYPES = {
    "Select",
    "Union",
    "Intersect",
    "Except",
}

FORBIDDEN_NODE_TYPES = {
    "Insert",
    "Update",
    "Delete",
    "Create",
    "Drop",
    "Alter",
    "Merge",
    "Command",
    "Copy",
    "Into",
    "Lock",
    "Transaction",
    "Commit",
    "Rollback",
    "Grant",
    "Revoke",
    "TruncateTable",
    "Attach",
    "Detach",
    "Pragma",
    "LoadData",
    "Call",
    "Execute",
    "Set",
    "Use",
    "Kill",
}

FORBIDDEN_FUNCTIONS = {
    "PG_SLEEP",
    "SLEEP",
    "BENCHMARK",
    "LOAD_FILE",
    "INTO_OUTFILE",
    "INTO_DUMPFILE",
    "XP_CMDSHELL",
}


def validate_sql(sql: str, database_type: str) -> str:
    """
    Validate that SQL contains exactly one safe read-only query.

    Returns normalized SQL or raises ValueError.
    """

    if not sql or not sql.strip():
        raise ValueError("SQL query cannot be empty.")

    if database_type not in SUPPORTED_DIALECTS:
        raise ValueError(
            f"Unsupported database dialect: {database_type}"
        )

    dialect = SUPPORTED_DIALECTS[database_type]

    try:
        statements = sqlglot.parse(sql, read=dialect)
    except sqlglot.errors.ParseError as exc:
        raise ValueError("SQL syntax is invalid.") from exc

    if len(statements) != 1 or statements[0] is None:
        raise ValueError("Exactly one SQL statement is allowed.")

    expression = statements[0]

    if type(expression).__name__ not in ALLOWED_QUERY_TYPES:
        raise ValueError("Only SELECT queries are allowed.")

    for node in expression.walk():
        node_type = type(node).__name__

        if node_type in FORBIDDEN_NODE_TYPES:
            raise ValueError(
                f"Unsafe SQL operation detected: {node_type}"
            )

        if isinstance(node, exp.Func):
            if isinstance(node, exp.Anonymous):
                function_name = node.name.upper()
            else:
                function_name = node.sql_name().upper()

            if function_name in FORBIDDEN_FUNCTIONS:
                raise ValueError(
                    f"Unsafe SQL function detected: {function_name}"
                )

    return expression.sql(dialect=dialect)
