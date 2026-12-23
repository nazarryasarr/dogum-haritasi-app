from fastapi.testclient import TestClient

from app.main import app

client = TestClient(app)


def test_health_check():
    response = client.get("/")
    assert response.status_code == 200
    assert response.json()["status"] == "online"


def test_calculate_birth_chart():
    payload = {
        "name": "Nazar",
        "year": 2005,
        "month": 7,
        "day": 25,
        "hour": 11,
        "minute": 0,
        "city": "Mersin",
        "latitude": 36.8121,
        "longitude": 34.6415,
    }
    response = client.post("/api/birth-chart", json=payload)
    assert response.status_code == 200
    data = response.json()
    assert data["core_placements"]["sign"] == "Aslan"
