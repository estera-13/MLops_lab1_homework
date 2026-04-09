from fastapi.testclient import TestClient
from src.main import app

client = TestClient(app)


def test_predict_endpoint():
    response = client.post("/predict", json={"text": "I like this lecture!"})
    assert response.status_code == 200
    assert "prediction" in response.json()
    assert response.json()["prediction"] in ["positive", "neutral", "negative"]
