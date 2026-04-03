from fastapi.testclient import TestClient

from app.main import app


def test_register_and_login():
    with TestClient(app) as client:
        register_response = client.post(
            "/auth/register",
            json={
                "name": "Test User",
                "email": "test@mail.com",
                "password": "123456",
                "role": "customer",
            },
        )
        assert register_response.status_code == 200
        assert register_response.json()["user"]["role"] == "customer"

        login_response = client.post(
            "/auth/login",
            json={"email": "test@mail.com", "password": "123456"},
        )
        assert login_response.status_code == 200
        assert "access_token" in login_response.json()
