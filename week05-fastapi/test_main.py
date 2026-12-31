from fastapi.testclient import TestClient
from main import app

client = TestClient(app)

HOUSE = {"OverallQual": 7, "YearBuilt": 2003, "GrLivArea": 1710, "GarageCars": 2,
         "TotalBsmtSF": 856, "Neighborhood": "CollgCr", "KitchenQual": "Gd"}


def test_health():
    response = client.get("/health")
    assert response.status_code == 200
    assert response.json() == {"status": "ok"}

def test_good_house():
    response = client.post("/predict", json=HOUSE)
    assert response.status_code == 200
    assert response.json()["price"] > 0

def test_quality_too_high():
    response = client.post("/predict", json={**HOUSE, "OverallQual": 50})
    assert response.status_code == 422

def test_unknown_neighborhood():
    response = client.post("/predict", json={**HOUSE, "Neighborhood": "Mars"})
    assert response.status_code == 400