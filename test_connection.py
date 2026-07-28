from sqlalchemy import text

from src.db.database import engine

try:
    with engine.connect() as connection:
        result = connection.execute(text("select 1"))
        print(result.scalar())

    print("Connected to Azure SQL successfully!")

except Exception as ex:
    print(ex)