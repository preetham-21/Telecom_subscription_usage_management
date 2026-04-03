from __future__ import annotations

from datetime import datetime, timedelta, timezone

from app.core.config import settings
from app.core.security import hash_password


async def _collection_count(collection) -> int:
    if hasattr(collection, "count_documents"):
        return await collection.count_documents({})
    return len(getattr(collection, "items", []))


async def _insert_many(collection, documents: list[dict]) -> None:
    for document in documents:
        await collection.insert_one(document)


async def seed_sample_data(db) -> None:
    if not settings.SEED_SAMPLE_DATA or settings.USE_IN_MEMORY_DB:
        return

    users = db["users"]
    plans = db["plans"]
    sims = db["sims"]
    usage = db["usage"]
    recharges = db["recharges"]
    recharge_requests = db["recharge_requests"]

    if any(
        [
            await _collection_count(users),
            await _collection_count(plans),
            await _collection_count(sims),
        ]
    ):
        return

    now = datetime.now(timezone.utc)

    sample_users = [
        {
            "_id": "admin-demo-001",
            "name": "Asha Menon",
            "email": "admin@telecom.local",
            "password": hash_password("admin123"),
            "role": "admin",
            "is_active": True,
        },
        {
            "_id": "agent-demo-001",
            "name": "Rahul Verma",
            "email": "agent@telecom.local",
            "password": hash_password("agent123"),
            "role": "agent",
            "is_active": True,
        },
        {
            "_id": "cust-demo-001",
            "name": "Priya Sharma",
            "email": "priya@example.com",
            "password": hash_password("customer123"),
            "role": "customer",
            "is_active": True,
        },
        {
            "_id": "cust-demo-002",
            "name": "Daniel Brooks",
            "email": "daniel@example.com",
            "password": hash_password("customer123"),
            "role": "customer",
            "is_active": True,
        },
    ]

    sample_plans = [
        {
            "_id": "plan-demo-001",
            "name": "Unlimited Max 5G",
            "price": 699,
            "validity_days": 28,
            "data_limit": "3GB/day",
            "calls": "Unlimited",
            "description": "Premium everyday package for streamers, remote workers, and families.",
            "category": "Premium",
            "speed": "Priority 5G",
            "sms_benefits": "100 SMS/day",
            "popular": True,
        },
        {
            "_id": "plan-demo-002",
            "name": "Value Smart 4G",
            "price": 299,
            "validity_days": 28,
            "data_limit": "1.5GB/day",
            "calls": "Unlimited",
            "description": "Balanced value plan with good daily data for work, socials, and maps.",
            "category": "Value",
            "speed": "4G/5G ready",
            "sms_benefits": "100 SMS/day",
            "popular": True,
        },
        {
            "_id": "plan-demo-003",
            "name": "Lite Talktime Pack",
            "price": 149,
            "validity_days": 21,
            "data_limit": "6GB total",
            "calls": "Unlimited",
            "description": "Affordable top-up focused on calls and light browsing.",
            "category": "Saver",
            "speed": "4G",
            "sms_benefits": "300 SMS total",
            "popular": False,
        },
        {
            "_id": "plan-demo-004",
            "name": "Weekend Stream Pack",
            "price": 399,
            "validity_days": 14,
            "data_limit": "2GB/day + OTT bundle",
            "calls": "Unlimited",
            "description": "Entertainment-friendly short-term plan with streaming-heavy usage in mind.",
            "category": "Entertainment",
            "speed": "5G",
            "sms_benefits": "100 SMS/day",
            "popular": False,
        },
        {
            "_id": "plan-demo-005",
            "name": "Business Pro Connect",
            "price": 899,
            "validity_days": 30,
            "data_limit": "4GB/day",
            "calls": "Unlimited + ISD bundle",
            "description": "High-priority plan for field teams, executives, and nonstop business communication.",
            "category": "Business",
            "speed": "Priority 5G",
            "sms_benefits": "250 SMS/day",
            "popular": True,
        },
        {
            "_id": "plan-demo-006",
            "name": "Student Flex Pack",
            "price": 219,
            "validity_days": 24,
            "data_limit": "1GB/day + night booster",
            "calls": "Unlimited",
            "description": "Affordable study-and-social package for students and younger users.",
            "category": "Youth",
            "speed": "4G/5G ready",
            "sms_benefits": "100 SMS/day",
            "popular": False,
        },
    ]

    sample_sims = [
        {
            "_id": "sim-demo-001",
            "mobile_number": "9876543210",
            "user_id": "cust-demo-001",
            "status": "active",
            "activated_by": "agent-demo-001",
            "nickname": "Primary Work SIM",
            "circle": "Chennai",
        },
        {
            "_id": "sim-demo-002",
            "mobile_number": "9123456789",
            "user_id": "cust-demo-001",
            "status": "active",
            "activated_by": "agent-demo-001",
            "nickname": "Travel eSIM",
            "circle": "Bengaluru",
        },
        {
            "_id": "sim-demo-003",
            "mobile_number": "9988776655",
            "user_id": "cust-demo-002",
            "status": "active",
            "activated_by": "agent-demo-001",
            "nickname": "Family SIM",
            "circle": "Mumbai",
        },
        {
            "_id": "sim-demo-004",
            "mobile_number": "9012345678",
            "user_id": "cust-demo-001",
            "status": "active",
            "activated_by": "agent-demo-001",
            "nickname": "Tablet Data SIM",
            "circle": "Hyderabad",
        },
        {
            "_id": "sim-demo-005",
            "mobile_number": "9090909090",
            "user_id": "cust-demo-002",
            "status": "active",
            "activated_by": "agent-demo-001",
            "nickname": "Backup Roaming SIM",
            "circle": "Delhi",
        },
    ]

    sample_usage = [
        {
            "_id": "usage-demo-001",
            "sim_id": "sim-demo-001",
            "data_used": 420,
            "call_minutes": 64,
            "sms_count": 7,
            "recorded_at": (now - timedelta(days=6)).isoformat(),
        },
        {
            "_id": "usage-demo-002",
            "sim_id": "sim-demo-001",
            "data_used": 540,
            "call_minutes": 82,
            "sms_count": 12,
            "recorded_at": (now - timedelta(days=5)).isoformat(),
        },
        {
            "_id": "usage-demo-003",
            "sim_id": "sim-demo-001",
            "data_used": 610,
            "call_minutes": 93,
            "sms_count": 15,
            "recorded_at": (now - timedelta(days=4)).isoformat(),
        },
        {
            "_id": "usage-demo-004",
            "sim_id": "sim-demo-001",
            "data_used": 690,
            "call_minutes": 111,
            "sms_count": 17,
            "recorded_at": (now - timedelta(days=3)).isoformat(),
        },
        {
            "_id": "usage-demo-005",
            "sim_id": "sim-demo-001",
            "data_used": 780,
            "call_minutes": 145,
            "sms_count": 18,
            "recorded_at": (now - timedelta(days=2)).isoformat(),
        },
        {
            "_id": "usage-demo-006",
            "sim_id": "sim-demo-002",
            "data_used": 150,
            "call_minutes": 18,
            "sms_count": 4,
            "recorded_at": (now - timedelta(days=6)).isoformat(),
        },
        {
            "_id": "usage-demo-007",
            "sim_id": "sim-demo-002",
            "data_used": 220,
            "call_minutes": 32,
            "sms_count": 6,
            "recorded_at": (now - timedelta(days=4)).isoformat(),
        },
        {
            "_id": "usage-demo-008",
            "sim_id": "sim-demo-002",
            "data_used": 310,
            "call_minutes": 40,
            "sms_count": 9,
            "recorded_at": (now - timedelta(days=1)).isoformat(),
        },
        {
            "_id": "usage-demo-009",
            "sim_id": "sim-demo-003",
            "data_used": 510,
            "call_minutes": 88,
            "sms_count": 11,
            "recorded_at": (now - timedelta(hours=18)).isoformat(),
        },
        {
            "_id": "usage-demo-010",
            "sim_id": "sim-demo-004",
            "data_used": 980,
            "call_minutes": 12,
            "sms_count": 1,
            "recorded_at": (now - timedelta(days=1, hours=4)).isoformat(),
        },
        {
            "_id": "usage-demo-011",
            "sim_id": "sim-demo-005",
            "data_used": 260,
            "call_minutes": 54,
            "sms_count": 8,
            "recorded_at": (now - timedelta(days=2, hours=8)).isoformat(),
        },
    ]

    sample_recharges = [
        {
            "_id": "recharge-demo-001",
            "sim_id": "sim-demo-001",
            "plan_id": "plan-demo-001",
            "amount": 699,
            "status": "success",
            "source": "seeded",
            "initiated_by": "admin-demo-001",
            "recharged_at": (now - timedelta(days=5)).isoformat(),
        },
        {
            "_id": "recharge-demo-002",
            "sim_id": "sim-demo-003",
            "plan_id": "plan-demo-002",
            "amount": 299,
            "status": "success",
            "source": "seeded",
            "initiated_by": "admin-demo-001",
            "recharged_at": (now - timedelta(days=3)).isoformat(),
        },
    ]

    sample_requests = [
        {
            "_id": "request-demo-001",
            "user_id": "cust-demo-001",
            "sim_id": "sim-demo-002",
            "plan_id": "plan-demo-002",
            "status": "pending",
            "amount": 299,
            "customer_note": "Need extra data before my outstation trip this weekend.",
            "requested_at": (now - timedelta(hours=6)).isoformat(),
            "requested_by_role": "customer",
            "sim_mobile_number": "9123456789",
            "plan_name": "Value Smart 4G",
            "customer_name": "Priya Sharma",
        }
    ]

    await _insert_many(users, sample_users)
    await _insert_many(plans, sample_plans)
    await _insert_many(sims, sample_sims)
    await _insert_many(usage, sample_usage)
    await _insert_many(recharges, sample_recharges)
    await _insert_many(recharge_requests, sample_requests)
