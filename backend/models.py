from sqlalchemy import Column, Integer, String, Float, Boolean, ForeignKey
from sqlalchemy.orm import relationship
from .database import Base

class Role(Base):
    __tablename__ = "roles"

    id = Column(Integer, primary_key=True, index=True)
    name = Column(String, unique=True, index=True)
    permissions = Column(String) # Storing as comma-separated string for simplicity

class Booking(Base):
    __tablename__ = "bookings"

    id = Column(Integer, primary_key=True, index=True)
    passenger_id = Column(Integer) # Placeholder for user management
    pickup_location = Column(String)
    dropoff_location = Column(String)
    vehicle_class = Column(String)
    status = Column(String, default="pending") # pending, assigned, in_progress, completed, cancelled
    driver_id = Column(Integer, nullable=True) # Assigned driver

class Payment(Base):
    __tablename__ = "payments"

    id = Column(Integer, primary_key=True, index=True)
    booking_id = Column(Integer, ForeignKey("bookings.id"))
    amount = Column(Float)
    payment_method = Column(String)
    status = Column(String, default="pending") # pending, completed, failed

    booking = relationship("Booking")
