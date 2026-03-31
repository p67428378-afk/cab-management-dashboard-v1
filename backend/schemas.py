from pydantic import BaseModel
from typing import List, Optional

class RoleBase(BaseModel):
    name: str
    permissions: List[str]

class RoleCreate(RoleBase):
    pass

class Role(RoleBase):
    id: int

    class Config:
        from_attributes = True

class BookingBase(BaseModel):
    passenger_id: int
    pickup_location: str
    dropoff_location: str
    vehicle_class: str

class BookingCreate(BookingBase):
    pass

class BookingUpdate(BaseModel):
    driver_id: int

class Booking(BookingBase):
    id: int
    status: str
    driver_id: Optional[int] = None

    class Config:
        from_attributes = True

class PaymentBase(BaseModel):
    booking_id: int
    amount: float
    payment_method: str

class PaymentCreate(PaymentBase):
    pass

class Payment(PaymentBase):
    id: int
    status: str

    class Config:
        from_attributes = True

class TrackingData(BaseModel):
    driver_id: int
    latitude: float
    longitude: float
    status: str

class ReportData(BaseModel):
    total_rides: int
    total_revenue: float
    active_drivers: int
    avg_wait_time: float
