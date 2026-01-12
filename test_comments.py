import pytest
from app import create_app, db
from models import Task

@pytest.fixture
def client():
    app = create_app()
    with app.test_client() as client:
        with app.app_context():
            db.create_all()
            task = Task(title="Test Task")
            db.session.add(task)
            db.session.commit()
        yield client

def test_add_comment(client):
    res = client.post("/api/tasks/1/comments", json={"content": "Nice task"})
    assert res.status_code == 201

def test_get_comments(client):
    client.post("/api/tasks/1/comments", json={"content": "Hello"})
    res = client.get("/api/tasks/1/comments")
    assert len(res.json) == 1

def test_update_comment(client):
    res = client.post("/api/tasks/1/comments", json={"content": "Old"})
    cid = res.json["id"]
    res = client.put(f"/api/comments/{cid}", json={"content": "New"})
    assert res.status_code == 200

def test_delete_comment(client):
    res = client.post("/api/tasks/1/comments", json={"content": "Delete me"})
    cid = res.json["id"]
    res = client.delete(f"/api/comments/{cid}")
    assert res.status_code == 200
