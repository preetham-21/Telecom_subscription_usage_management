from app.exceptions.custom_exceptions import NotFoundException


class AdminService:
    def __init__(self, user_repo, sim_repo, plan_repo, usage_repo, recharge_repo):
        self.user_repo = user_repo
        self.sim_repo = sim_repo
        self.plan_repo = plan_repo
        self.usage_repo = usage_repo
        self.recharge_repo = recharge_repo

    async def get_users(self):
        return await self.user_repo.get_all()

    async def delete_user(self, user_id: str):
        user = await self.user_repo.get_by_id(user_id)
        if not user:
            raise NotFoundException("User not found")
        await self.user_repo.delete(user_id)
        return {"message": "User deleted"}

    async def get_overview(self):
        users = await self.user_repo.get_all()
        sims = await self.sim_repo.get_all()
        plans = await self.plan_repo.get_all()
        usage = await self.usage_repo.get_all()
        recharge_requests = await self.recharge_repo.get_requests()
        recharges = await self.recharge_repo.get_all_history()
        user_lookup = {user["_id"]: user for user in users}

        enriched_requests = []
        for request in recharge_requests:
            enriched = dict(request)
            customer = user_lookup.get(request.get("user_id"))
            if customer:
                enriched["customer_name"] = customer.get("name")
                enriched["customer_email"] = customer.get("email")
            enriched_requests.append(enriched)

        metrics = {
            "total_users": len(users),
            "customers": len([user for user in users if user.get("role") == "customer"]),
            "active_sims": len([sim for sim in sims if sim.get("status") == "active"]),
            "plans_live": len(plans),
            "pending_requests": len(
                [request for request in enriched_requests if request.get("status") == "pending"]
            ),
            "today_recharges": len(recharges),
        }

        return {
            "metrics": metrics,
            "users": users,
            "sims": sims,
            "plans": plans,
            "usage": usage,
            "recharge_requests": enriched_requests,
            "recharges": recharges,
        }
