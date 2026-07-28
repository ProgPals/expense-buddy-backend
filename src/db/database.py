from urllib.parse import quote_plus

from sqlalchemy import create_engine

from src.core.settings import settings

connection_string = (
    "DRIVER={ODBC Driver 18 for SQL Server};"
    f"SERVER={settings.database_server},{settings.database_port};"
    f"DATABASE={settings.database_name};"
    f"UID={settings.database_username};"
    f"PWD={settings.database_password};"
    "Encrypt=yes;"
    "TrustServerCertificate=no;"
    "Connection Timeout=30;"
)

DATABASE_URL = (
    f"mssql+pyodbc:///?odbc_connect={quote_plus(connection_string)}"
)

engine = create_engine(
    DATABASE_URL,
    echo=settings.debug,
    pool_pre_ping=True,
)