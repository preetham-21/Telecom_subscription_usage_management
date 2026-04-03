from datetime import datetime, timezone

from app.exceptions.custom_exceptions import BadRequestException, NotFoundException


class RechargeService:
    def __init__(self, recharge_repo, sim_repo, plan_repo):
        self.recharge_repo = recharge_repo
        self.sim_repo = sim_repo
        self.plan_repo = plan_repo

    async def recharge(self, data, actor: dict | None = None):
        sim = await self.sim_repo.get_by_id(data.sim_id)
        if not sim:
            raise NotFoundException("SIM not found")

        plan = await self.plan_repo.get_by_id(data.plan_id)
        if not plan:
            raise NotFoundException("Plan not found")

        if actor and actor.get("role") == "customer" and sim["user_id"] != actor["sub"]:
            raise BadRequestException("Customers can recharge only their own SIMs")

        if sim["status"] != "active":
            raise BadRequestException("SIM is not active")

        recharge = {
            "sim_id": data.sim_id,
            "plan_id": data.plan_id,
            "amount": plan["price"],
            "status": "success",
            "source": "direct",
            "initiated_by": actor["sub"] if actor else "system",
            "recharged_at": datetime.now(timezone.utc).isoformat(),
        }

        created = await self.recharge_repo.create(recharge)
        return {"message": "Recharge successful", "recharge": created}

    async def request_recharge(self, data, actor: dict):
        sim = await self.sim_repo.get_by_id(data.sim_id)
        if not sim:
            raise NotFoundException("SIM not found")

        if actor.get("role") == "customer" and sim["user_id"] != actor["sub"]:
            raise BadRequestException("Customers can request recharge only for their own SIMs")

        plan = await self.plan_repo.get_by_id(data.plan_id)
        if not plan:
            raise NotFoundException("Plan not found")

        request = {
            "user_id": sim["user_id"],
            "sim_id": data.sim_id,
            "plan_id": data.plan_id,
            "status": "pending",
            "amount": plan["price"],
            "customer_note": data.customer_note,
            "requested_at": datetime.now(timezone.utc).isoformat(),
            "requested_by_role": actor.get("role", "customer"),
            "sim_mobile_number": sim.get("mobile_number"),
            "plan_name": plan.get("name"),
        }

        created = await self.recharge_repo.create_request(request)
        return {"message": "Recharge request submitted", "request": created}

    async def list_requests(self, actor: dict):
        if actor.get("role") == "admin":
            return await self.recharge_repo.get_requests()
        return await self.recharge_repo.get_requests_by_user(actor["sub"])

    async def approve_request(self, request_id: str, actor: dict, admin_note: str = ""):
        recharge_request = await self.recharge_repo.get_request_by_id(request_id)
        if not recharge_request:
            raise NotFoundException("Recharge request not found")
        if recharge_request["status"] != "pending":
            raise BadRequestException("Recharge request is already processed")

        created = await self.recharge(
            type("RechargePayload", (), {
                "sim_id": recharge_request["sim_id"],
                "plan_id": recharge_request["plan_id"],
            })(),
            actor=actor,
        )
        updated = await self.recharge_repo.update_request(
            request_id,
            {
                "status": "approved",
                "admin_note": admin_note,
                "approved_at": datetime.now(timezone.utc).isoformat(),
                "processed_by": actor["sub"],
                "recharge_id": created["recharge"]["_id"],
            },
        )
        return {"message": "Recharge request approved", "request": updated, "recharge": created["recharge"]}

    async def reject_request(self, request_id: str, actor: dict, admin_note: str = ""):
        recharge_request = await self.recharge_repo.get_request_by_id(request_id)
        if not recharge_request:
            raise NotFoundException("Recharge request not found")
        if recharge_request["status"] != "pending":
            raise BadRequestException("Recharge request is already processed")

        updated = await self.recharge_repo.update_request(
            request_id,
            {
                "status": "rejected",
                "admin_note": admin_note,
                "rejected_at": datetime.now(timezone.utc).isoformat(),
                "processed_by": actor["sub"],
            },
        )
        return {"message": "Recharge request rejected", "request": updated}

    async def history(self, sim_id: str, actor: dict | None = None):
        sim = await self.sim_repo.get_by_id(sim_id)
        if not sim:
            raise NotFoundException("SIM not found")
        if actor and actor.get("role") == "customer" and sim["user_id"] != actor["sub"]:
            raise BadRequestException("Customers can view history only for their own SIMs")
        return await self.recharge_repo.get_history(sim_id)
