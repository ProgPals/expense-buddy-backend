from sqlalchemy import text
from sqlalchemy.exc import SQLAlchemyError

from src.db.database import engine


class HealthService:

    @staticmethod
    def database_ping() -> bool:
        try:
            with engine.connect() as connection:
                connection.execute(text("SELECT 1"))
            return True

        except SQLAlchemyError:
            return False