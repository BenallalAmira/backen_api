from fastapi.testclient import TestClient
from api.main import app

client = TestClient(app)

def test_root():
    response = client.get("/")
    assert response.status_code == 200
    assert response.json()["message"] == "API MinIO opérationnelle"

def test_upload_endpoint_exists():
    response = client.post("/files/upload")
    assert response.status_code in (400, 422)
