from fastapi.testclient import TestClient

from app.main import app


def test_usage_flow():
    with TestClient(app) as client:
        customer_response = client.post(
            "/auth/register",
            json={
                "name": "Customer",
                "email": "customer2@test.com",
                "password": "123456",
                "role": "customer",
            },
        )
        customer_id = customer_response.json()["user"]["_id"]

        client.post(
            "/auth/register",
            json={
                "name": "Admin",
                "email": "admin2@test.com",
                "password": "123456",
                "role": "admin",
            },
        )
        admin_login = client.post(
            "/auth/login",
            json={"email": "admin2@test.com", "password": "123456"},
        )
        admin_headers = {"Authorization": f"Bearer {admin_login.json()['access_token']}"}

        client.post(
            "/auth/register",
            json={
                "name": "Agent",
                "email": "agent2@test.com",
                "password": "123456",
                "role": "agent",
            },
        )
        agent_login = client.post(
            "/auth/login",
            json={"email": "agent2@test.com", "password": "123456"},
        )
        agent_headers = {"Authorization": f"Bearer {agent_login.json()['access_token']}"}

        sim_response = client.post(
            "/sims/",
            json={"mobile_number": "9876543211", "user_id": customer_id},
            headers=agent_headers,
        )
        sim_id = sim_response.json()["sim"]["_id"]

        update_response = client.post(
            "/usage/",
            json={
                "sim_id": sim_id,
                "data_used": 100,
                "call_minutes": 10,
                "sms_count": 5,
            },
            headers=admin_headers,
        )
        assert update_response.status_code == 200

        usage_response = client.get(f"/usage/{sim_id}", headers=admin_headers)
        assert usage_response.status_code == 200
        assert isinstance(usage_response.json(), list)
        assert usage_response.json()[0]["data_used"] == 100
