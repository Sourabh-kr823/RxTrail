import redis
from fastapi import FastAPI, Response, status
from sqlalchemy import text

from app.config import settings
from app.db import engine

app = FastAPI(title="RxTrail")

# Short timeouts so the health check can't hang if Redis is unreachable.
redis_client = redis.Redis.from_url(
    settings.redis_url, socket_connect_timeout=1, socket_timeout=1
)


def check_postgres() -> dict:
    try:
        with engine.connect() as conn:
            conn.execute(text("SELECT 1"))
        return {"ok": True}
    except Exception as exc:
        return {"ok": False, "error": type(exc).__name__}


def check_redis() -> dict:
    try:
        redis_client.ping()
        return {"ok": True}
    except Exception as exc:
        return {"ok": False, "error": type(exc).__name__}


@app.get("/health")
def health(response: Response) -> dict:
    checks = {"postgres": check_postgres(), "redis": check_redis()}
    healthy = all(check["ok"] for check in checks.values())
    if not healthy:
        response.status_code = status.HTTP_503_SERVICE_UNAVAILABLE
    return {"status": "ok" if healthy else "degraded", "checks": checks}