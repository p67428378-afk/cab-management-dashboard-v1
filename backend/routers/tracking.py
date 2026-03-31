from fastapi import APIRouter
from typing import List
from .. import schemas

router = APIRouter()

# In a real application, this would fetch live data from a tracking service
@router.get("/live", response_model=List[schemas.TrackingData])
def get_live_tracking_data():
    # Mock data for demonstration
    return [
        {"driver_id": 1, "latitude": 34.052235, "longitude": -118.243683, "status": "en_route"},
        {"driver_id": 2, "latitude": 34.052235, "longitude": -118.243683, "status": "available"},
        {"driver_id": 3, "latitude": 34.052235, "longitude": -118.243683, "status": "en_route"},
    ]
