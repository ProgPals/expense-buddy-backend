from fastapi import APIRouter, status
from fastapi.responses import JSONResponse

from src.services.health_service import HealthService

router = APIRouter(
    prefix="/health",
    tags=["Health"],
)


@router.get("")
def health():
    return {"status": "UP", "service": "Expense Buddy API"}


@router.get("/database")
def database_health():

    if HealthService.database_ping():
        return {
            "status": "UP",
            "database": "Azure SQL",
        }

    return JSONResponse(
        status_code=status.HTTP_503_SERVICE_UNAVAILABLE,
        content={"status": "DOWN", "database": "Azure SQL"},
    )
