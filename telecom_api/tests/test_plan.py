from fastapi.testclient import TestClient

from app.main import app


def test_plan_crud():
    with TestClient(app) as client:
        client.post(
            "/auth/register",
            json={
                "name": "Admin",
                "email": "admin@test.com",
                "password": "123456",
                "role": "admin",
            },
        )

        login_response = client.post(
            "/auth/login",
            json={"email": "admin@test.com", "password": "123456"},
        )
        token = login_response.json()["access_token"]
        headers = {"Authorization": f"Bearer {token}"}

        create_response = client.post(
            "/plans/",
            json={
                "name": "Test Plan",
                "price": 199,
                "validity_days": 28,
                "data_limit": "1GB/day",
                "calls": "unlimited",
            },
            headers=headers,
        )
        assert create_response.status_code == 200
        plan_id = create_response.json()["plan"]["_id"]

        list_response = client.get("/plans/")
        assert list_response.status_code == 200
        assert len(list_response.json()) == 1

        update_response = client.put(
            f"/plans/{plan_id}",
            json={
                "name": "Updated Plan",
                "price": 249,
                "validity_days": 30,
                "data_limit": "2GB/day",
                "calls": "unlimited",
            },
            headers=headers,
        )
        assert update_response.status_code == 200
        assert update_response.json()["plan"]["name"] == "Updated Plan"
