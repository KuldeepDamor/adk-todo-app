import pytest
from fastapi.testclient import TestClient
from app import app, init_db

@pytest.fixture(autouse=True)
def setup_test_db(tmp_path, monkeypatch):
    db_file = tmp_path / "test_todos.db"
    monkeypatch.setenv("DB_PATH", str(db_file))
    init_db()

@pytest.fixture
def client():
    return TestClient(app)

def test_list_todos_empty(client):
    response = client.get("/todos/")
    assert response.status_code == 200
    assert response.json() == []

def test_create_todo(client):
    response = client.post("/todos/", json={"title": "Test Todo", "description": "Test Desc"})
    assert response.status_code == 201
    data = response.json()
    assert data["id"] == 1
    assert data["title"] == "Test Todo"
    assert data["description"] == "Test Desc"
    assert data["completed"] is False

def test_get_todo(client):
    client.post("/todos/", json={"title": "Find Me"})
    response = client.get("/todos/1")
    assert response.status_code == 200
    data = response.json()
    assert data["id"] == 1
    assert data["title"] == "Find Me"
    assert data["completed"] is False

def test_get_todo_not_found(client):
    response = client.get("/todos/999")
    assert response.status_code == 404
    assert response.json() == {"detail": "Todo not found"}

def test_update_todo(client):
    client.post("/todos/", json={"title": "Original Title"})
    response = client.put("/todos/1", json={"title": "Updated Title", "completed": True})
    assert response.status_code == 200
    data = response.json()
    assert data["title"] == "Updated Title"
    assert data["completed"] is True

def test_update_todo_not_found(client):
    response = client.put("/todos/999", json={"title": "Nonexistent"})
    assert response.status_code == 404
    assert response.json() == {"detail": "Todo not found"}

def test_delete_todo(client):
    client.post("/todos/", json={"title": "Delete Me"})
    response = client.delete("/todos/1")
    assert response.status_code == 204
    
    # Verify it's gone
    response_get = client.get("/todos/1")
    assert response_get.status_code == 404

def test_delete_todo_not_found(client):
    response = client.delete("/todos/999")
    assert response.status_code == 404
    assert response.json() == {"detail": "Todo not found"}

def test_toggle_todo(client):
    client.post("/todos/", json={"title": "Toggle Me"})
    
    # Toggle from False to True
    response = client.patch("/todos/1/toggle")
    assert response.status_code == 200
    assert response.json()["completed"] is True
    
    # Toggle from True back to False
    response2 = client.patch("/todos/1/toggle")
    assert response2.status_code == 200
    assert response2.json()["completed"] is False

def test_toggle_todo_not_found(client):
    response = client.patch("/todos/999/toggle")
    assert response.status_code == 404
    assert response.json() == {"detail": "Todo not found"}

def test_read_root_html(client):
    response = client.get("/")
    assert response.status_code == 200
    assert "text/html" in response.headers["content-type"]
    assert "<title>Todo App</title>" in response.text
