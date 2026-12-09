from sqlalchemy import create_engine
from sqlalchemy.orm import sessionmaker

from app.config import settings

# One engine per process, holding a pool of reusable connections.
# pool_pre_ping=True drops dead connections (e.g. after Postgres restarts).
engine = create_engine(settings.database_url, pool_pre_ping=True)

SessionLocal = sessionmaker(bind=engine, expire_on_commit=False)