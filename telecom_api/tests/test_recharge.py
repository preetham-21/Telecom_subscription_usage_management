from fastapi.testclient import TestClient

from app.main import app


def test_recharge_flow():
    with TestClient(app) as client:
        customer_response = client.post(
            "/auth/register",
            json={
                "name": "Customer",
                "email": "user@test.com",
                "password": "123456",
                "role": "customer",
            },
        )
        customer_id = customer_response.json()["user"]["_id"]

        client.post(
            "/auth/register",
            json={
                "name": "Admin",
                "email": "admin@test.com",
                "password": "123456",
                "role": "admin",
            },
        )
        admin_login = client.post(
            "/auth/login",
            json={"email": "admin@test.com", "password": "123456"},
        )
        admin_headers = {"Authorization": f"Bearer {admin_login.json()['access_token']}"}

        plan_response = client.post(
            "/plans/",
            json={
                "name": "Recharge Plan",
                "price": 299,
                "validity_days": 28,
                "data_limit": "1.5GB/day",
                "calls": "unlimited",
            },
            headers=admin_headers,
        )
        plan_id = plan_response.json()["plan"]["_id"]

        client.post(
            "/auth/register",
            json={
                "name": "Agent",
                "email": "agent@test.com",
                "password": "123456",
                "role": "agent",
            },
        )
        agent_login = client.post(
            "/auth/login",
            json={"email": "agent@test.com", "password": "123456"},
        )
        agent_headers = {"Authorization": f"Bearer {agent_login.json()['access_token']}"}

        sim_response = client.post(
            "/sims/",
            json={"mobile_number": "9876543210", "user_id": customer_id},
            headers=agent_headers,
        )
        sim_id = sim_response.json()["sim"]["_id"]

        customer_login = client.post(
            "/auth/login",
            json={"email": "user@test.com", "password": "123456"},
        )
        customer_headers = {
            "Authorization": f"Bearer {customer_login.json()['access_token']}"
        }

        recharge_response = client.post(
            "/recharge/",
            json={"sim_id": sim_id, "plan_id": plan_id},
            headers=customer_headers,
        )
        assert recharge_response.status_code == 200
        assert recharge_response.json()["message"] == "Recharge successful"
