from fastapi.testclient import TestClient

from app.main import app


def test_sim_flow():
    with TestClient(app) as client:
        customer_response = client.post(
            "/auth/register",
            json={
                "name": "Customer",
                "email": "customer@test.com",
                "password": "123456",
                "role": "customer",
            },
        )
        customer_id = customer_response.json()["user"]["_id"]

        client.post(
            "/auth/register",
            json={
                "name": "Agent",
                "email": "agent@test.com",
                "password": "123456",
                "role": "agent",
            },
        )

        login_response = client.post(
            "/auth/login",
            json={"email": "agent@test.com", "password": "123456"},
        )
        token = login_response.json()["access_token"]
        headers = {"Authorization": f"Bearer {token}"}

        activate_response = client.post(
            "/sims/",
            json={"mobile_number": "9876543210", "user_id": customer_id},
            headers=headers,
        )
        assert activate_response.status_code == 200
        assert activate_response.json()["message"] == "SIM activated"
        assert activate_response.json()["sim"]["status"] == "active"
