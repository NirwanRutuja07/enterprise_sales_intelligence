from fastapi.testclient import TestClient
from src.api.main import app

client = TestClient(app)

def test_health():
    response = client.get("/health")
    assert response.status_code == 200
    assert response.json()["status"] == "healthy"

def test_kpis_requires_pipeline_data():
    # Endpoint may be 200 when ETL has been run, or 503 before it.
    response = client.get("/kpis")
    assert response.status_code in (200, 503)
