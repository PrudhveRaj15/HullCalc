"""Integration tests for the FastAPI endpoints using FastAPI's TestClient.

TestClient wraps our app with httpx so we can hit real routes without
spinning up a uvicorn server.
"""

from __future__ import annotations

from fastapi.testclient import TestClient

from app.main import app

client = TestClient(app)


class TestMetaEndpoints:
    def test_root(self) -> None:
        r = client.get("/")
        assert r.status_code == 200
        body = r.json()
        assert body["service"] == "HullCalc API"
        assert body["docs"] == "/docs"

    def test_health(self) -> None:
        r = client.get("/health")
        assert r.status_code == 200
        assert r.json() == {"status": "ok"}

    def test_openapi_schema_available(self) -> None:
        r = client.get("/openapi.json")
        assert r.status_code == 200
        assert r.json()["info"]["title"] == "HullCalc API"


class TestBlockCoefficientEndpoint:
    def test_valid_input(self) -> None:
        r = client.post(
            "/api/v1/block-coefficient",
            json={"volume": 12480, "length": 120, "beam": 20, "draught": 8},
        )
        assert r.status_code == 200
        data = r.json()
        assert data["name"].startswith("Block Coefficient")
        assert abs(data["value"] - 0.65) < 0.001
        assert data["unit"] == "dimensionless"
        assert "formula" in data
        assert "description" in data

    def test_negative_input_rejected(self) -> None:
        r = client.post(
            "/api/v1/block-coefficient",
            json={"volume": -1, "length": 120, "beam": 20, "draught": 8},
        )
        assert r.status_code == 422

    def test_missing_field_rejected(self) -> None:
        r = client.post("/api/v1/block-coefficient", json={"volume": 100})
        assert r.status_code == 422

    def test_string_input_rejected(self) -> None:
        r = client.post(
            "/api/v1/block-coefficient",
            json={"volume": "abc", "length": 120, "beam": 20, "draught": 8},
        )
        assert r.status_code == 422

    def test_cb_over_one_rejected(self) -> None:
        r = client.post(
            "/api/v1/block-coefficient",
            json={"volume": 1000, "length": 5, "beam": 5, "draught": 5},
        )
        assert r.status_code == 422
        assert "Cb" in r.json()["detail"]


class TestDisplacementEndpoint:
    def test_default_sea_water(self) -> None:
        r = client.post("/api/v1/displacement", json={"volume": 10000})
        assert r.status_code == 200
        assert abs(r.json()["value"] - 10250.0) < 0.1

    def test_fresh_water(self) -> None:
        r = client.post(
            "/api/v1/displacement", json={"volume": 10000, "water_density": 1000}
        )
        assert r.status_code == 200
        assert abs(r.json()["value"] - 10000.0) < 0.1


class TestFroudeEndpoint:
    def test_valid(self) -> None:
        r = client.post("/api/v1/froude-number", json={"velocity": 12.86, "length": 200})
        assert r.status_code == 200
        assert abs(r.json()["value"] - 0.291) < 0.001


class TestReynoldsEndpoint:
    def test_default_viscosity(self) -> None:
        r = client.post("/api/v1/reynolds-number", json={"velocity": 10, "length": 100})
        assert r.status_code == 200
        assert r.json()["value"] > 1e8


class TestWettedSurfaceEndpoint:
    def test_valid(self) -> None:
        r = client.post(
            "/api/v1/wetted-surface-area",
            json={"length": 200, "draught": 10, "volume": 30000},
        )
        assert r.status_code == 200
        assert r.json()["value"] > 0


class TestMidshipEndpoint:
    def test_valid(self) -> None:
        r = client.post(
            "/api/v1/midship-coefficient",
            json={"midship_area": 155, "beam": 20, "draught": 8},
        )
        assert r.status_code == 200
        assert abs(r.json()["value"] - 155 / (20 * 8)) < 1e-6

    def test_cm_over_one_rejected(self) -> None:
        r = client.post(
            "/api/v1/midship-coefficient",
            json={"midship_area": 200, "beam": 10, "draught": 10},
        )
        assert r.status_code == 422
