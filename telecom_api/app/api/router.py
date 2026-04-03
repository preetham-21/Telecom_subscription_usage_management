from fastapi import APIRouter

from app.api.routes import admin, auth, plans, recharge, sims, usage, users

api_router = APIRouter()

api_router.include_router(auth.router, prefix="/auth", tags=["Auth"])
api_router.include_router(plans.router, prefix="/plans", tags=["Plans"])
api_router.include_router(sims.router, prefix="/sims", tags=["SIMs"])
api_router.include_router(recharge.router, prefix="/recharge", tags=["Recharge"])
api_router.include_router(usage.router, prefix="/usage", tags=["Usage"])
api_router.include_router(users.router, prefix="/users", tags=["Users"])
api_router.include_router(admin.router, prefix="/admin", tags=["Admin"])
