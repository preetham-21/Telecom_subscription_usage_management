# Telecom Subscription and Usage Management System

FastAPI backend for telecom user onboarding, SIM activation, recharge, usage tracking, and admin operations.

## Run locally

```bash
pip install -r requirements.txt
uvicorn app.main:app --reload
```

The API is available at:

- `http://127.0.0.1:8000`
- `http://127.0.0.1:8000/docs`

Routes are exposed both with and without the `/api` prefix during frontend integration.

## Main flows

- Register and log in users with `customer`, `agent`, or `admin` roles
- Create and list plans
- Activate SIMs for customers
- Recharge active SIMs against plans
- Record and fetch usage

## Notes

- The current backend uses an in-memory data store so it works immediately in local development and tests.
- Mongo settings are still kept in `.env` for future persistence work if you want to switch to a real database next.
