import pytest
from fastapi.testclient import TestClient
from app.main import app

client = TestClient(app)

def test_read_all():
    response = client.get('/employee/all')
    assert response.status_code == 200