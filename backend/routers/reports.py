from fastapi import APIRouter
from .. import schemas

router = APIRouter()

@router.get("/daily", response_model=schemas.ReportData)
def get_daily_report():
    # In a real app, this would query the database and perform calculations
    # For now, we'll return mock data
    return {
        "total_rides": 1240,
        "total_revenue": 142500.00,
        "active_drivers": 45,
        "avg_wait_time": 4.2
    }
