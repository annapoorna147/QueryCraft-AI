from unittest.mock import patch

from fastapi.testclient import TestClient

from app.main import app

client = TestClient(app)


def test_generate_sql_postgresql():
    with patch(
        "app.api.routes.sql.generate_schema_context",
        return_value='{"tables": ["employees"]}',
    ), patch(
        "app.api.routes.sql.generate_sql",
        return_value="SELECT name FROM employees",
    ):
        response = client.post(
            "/api/sql/generate",
            json={
                "question": "Show employee names",
                "database_type": "postgresql",
            },
        )

    assert response.status_code == 200
    assert response.json()["status"] == "success"
    assert response.json()["generated_sql"] == "SELECT name FROM employees"


def test_generate_sql_mysql():
    with patch(
        "app.api.routes.sql.generate_schema_context",
        return_value='{"tables": ["employees"]}',
    ), patch(
        "app.api.routes.sql.generate_sql",
        return_value="SELECT name FROM employees",
    ):
        response = client.post(
            "/api/sql/generate",
            json={
                "question": "Show employee names",
                "database_type": "mysql",
            },
        )

    assert response.status_code == 200
    assert response.json()["database_type"] == "mysql"


def test_invalid_database_type():
    response = client.post(
        "/api/sql/generate",
        json={
            "question": "Show employee names",
            "database_type": "sqlite",
        },
    )

    assert response.status_code == 422


def test_question_too_short():
    response = client.post(
        "/api/sql/generate",
        json={
            "question": "Hi",
            "database_type": "postgresql",
        },
    )

    assert response.status_code == 422
