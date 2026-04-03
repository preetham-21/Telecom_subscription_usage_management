import time
from fastapi import HTTPException

class RateLimiter:
    def __init__(self):
        self.requests = {}

    def limit(self, key: str, limit: int = 5, window: int = 60):
        now = time.time()

        if key not in self.requests:
            self.requests[key] = []

        self.requests[key] = [
            t for t in self.requests[key] if now - t < window
        ]

        if len(self.requests[key]) >= limit:
            raise HTTPException(status_code=429, detail="Too many requests")

        self.requests[key].append(now)

rate_limiter = RateLimiter()