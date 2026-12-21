import pytest

from fastapi.testclient import TestClient

from app.main import app
from app.services import expense_service


client = TestClient(app)


@pytest.fixture(autouse=True)
def reset_expenses():

    expense_service.expenses.clear()
    expense_service.next_expense_id = 1

    yield

    expense_service.expenses.clear()
    expense_service.next_expense_id = 1


# Test home endpoint
def test_home():

    response = client.get("/")

    assert response.status_code == 200


# Test expense creation
def test_create_expense():

    response = client.post(
        "/expenses",
        json={
            "title": "Fuel",
            "amount": 7000
        }
    )

    assert response.status_code == 201

    data = response.json()

    assert data["id"] == 1
    assert data["title"] == "Fuel"
    assert data["amount"] == 7000


# Test retrieving expenses
def test_get_expenses():

    client.post(
        "/expenses",
        json={
            "title": "Groceries",
            "amount": 5000
        }
    )

    response = client.get("/expenses")

    assert response.status_code == 200
    assert len(response.json()) == 1


# Test updating expenses
def test_update_expense():

    created = client.post(
        "/expenses",
        json={
            "title": "Fuel",
            "amount": 7000
        }
    )

    expense_id = created.json()["id"]

    response = client.put(
        f"/expenses/{expense_id}",
        json={
            "title": "Transportation",
            "amount": 10000
        }
    )

    assert response.status_code == 200
    assert response.json()["amount"] == 10000


# Test deleting expenses
def test_delete_expense():

    created = client.post(
        "/expenses",
        json={
            "title": "Internet",
            "amount": 12000
        }
    )

    expense_id = created.json()["id"]

    response = client.delete(
        f"/expenses/{expense_id}"
    )

    assert response.status_code == 200

    remaining = client.get("/expenses")

    assert remaining.json() == []


# Test invalid amount
def test_negative_amount():

    response = client.post(
        "/expenses",
        json={
            "title": "Fuel",
            "amount": -5000
        }
    )

    assert response.status_code == 422


# Test missing expense
def test_missing_expense():

    response = client.delete("/expenses/999")

    assert response.status_code == 404
