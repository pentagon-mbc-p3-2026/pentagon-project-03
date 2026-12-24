"""Public health contract and generated API documentation checks."""

from fastapi.testclient import TestClient

from backend.main import app


client = TestClient(app)


def test_health_contract():
    response = client.get("/health")
    assert response.status_code == 200
    assert response.headers["content-type"] == "application/json"
    assert response.json() == {"status": "ok"}


def test_health_is_read_only():
    assert client.post("/health").status_code == 405


def test_swagger_document():
    response = client.get("/docs")
    assert response.status_code == 200
    assert "text/html" in response.headers["content-type"]
    assert "SwaggerUIBundle" in response.text
    assert "/openapi.json" in response.text


def test_openapi_health_schema():
    response = client.get("/openapi.json")
    assert response.status_code == 200
    schema = response.json()
    assert schema["openapi"].startswith("3.")
    success = schema["paths"]["/health"]["get"]["responses"]["200"]
    assert success["content"]["application/json"]["schema"]["$ref"] == "#/components/schemas/HealthResponse"
    model = schema["components"]["schemas"]["HealthResponse"]
    assert model["required"] == ["status"]
    assert model["properties"]["status"]["const"] == "ok"
