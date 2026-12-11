import pytest
from fastapi.testclient import TestClient

from app.main import app

client = TestClient(app)


@pytest.mark.parametrize(
    "database_type",
    ["postgresql", "mysql"],
)
def test_schema_endpoint(database_type):
    response = client.get(f"/api/schema/{database_type}")

    assert response.status_code == 200

    data = response.json()

    assert data["database"] == database_type
    assert "tables" in data
    assert "relationships" in data
    assert "summary" in data


@pytest.mark.parametrize(
    "database_type",
    ["postgresql", "mysql"],
)
def test_schema_endpoint_contains_employee_table(database_type):
    response = client.get(f"/api/schema/{database_type}")

    assert response.status_code == 200

    table_names = {
        table["table_name"]
        for table in response.json()["tables"]
    }

    assert "employees" in table_names
    assert "departments" in table_names


def test_invalid_database_type():
    response = client.get("/api/schema/oracle")

    assert response.status_code == 422
