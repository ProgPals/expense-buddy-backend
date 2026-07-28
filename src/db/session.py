from sqlalchemy.orm import sessionmaker

from src.db.database import engine

SessionLocal = sessionmaker(
    bind=engine,
    autoflush=False,
    autocommit=False,
)