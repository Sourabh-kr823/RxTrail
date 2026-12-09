import redis 
import time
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
    start = time.perf_counter()
    try:
        with engine.connect() as conn:
            conn.execute(text("SELECT 1"))
        latency_ms = round((time.perf_counter() - start) * 1000, 1)
        return {"ok": True, "latency_ms": latency_ms}
    except Exception as exc:
        latency_ms = round((time.perf_counter() - start) * 1000, 1)
        return {"ok": False, "error": type(exc).__name__, "latency_ms": latency_ms}



def check_redis() -> dict:
    start = time.perf_counter()
    try:
        redis_client.ping()
        latency_ms = round((time.perf_counter() - start) * 1000, 1)
        return {"ok": True, "latency_ms": latency_ms}
    except Exception as exc:
        latency_ms = round((time.perf_counter() - start) * 1000, 1)
        return {"ok": False, "error": type(exc).__name__, "latency_ms": latency_ms}


@app.get("/health")
def health(response: Response) -> dict:
    checks = {"postgres": check_postgres(), "redis": check_redis()}
    healthy = all(check["ok"] for check in checks.values())
    if not healthy:
        response.status_code = status.HTTP_503_SERVICE_UNAVAILABLE
    return {"status": "ok" if healthy else "degraded", "checks": checks}