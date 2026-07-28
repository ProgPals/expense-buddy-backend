from fastapi import FastAPI

from src.api import ALL_ROUTERS
from src.core.settings import settings

app = FastAPI(title=settings.app_name, version="1.0.0")

for router in ALL_ROUTERS:
    app.include_router(router)


@app.get("/")
def root():
    return {
        "app": settings.app_name,
        "environment": settings.app_env,
    }