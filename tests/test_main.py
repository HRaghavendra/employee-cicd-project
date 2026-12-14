from fastapi.testclient import TestClient
from app.main import app

client = TestClient(app)


def test_home():
    response = client.get("/")

    assert response.status_code == 200

    assert response.json() == {
        "message": "Employee API is running!"
    }


def test_health():
    response = client.get("/health")

    assert response.status_code == 200

    assert response.json() == {
        "status": "healthy"
    }


def test_get_employees():

    response = client.get("/employees")

    assert response.status_code == 200

    assert len(response.json()) == 3


def test_get_employee():

    response = client.get("/employees/1")

    assert response.status_code == 200

    assert response.json()["name"] == "Ravi"


def test_employee_not_found():

    response = client.get("/employees/999")

    assert response.status_code == 404