from fastapi import FastAPI
from .routers import bookings, payments, reports, roles, tracking

app = FastAPI(
    title="Cab Management System API",
    description="API for managing cab operations, bookings, payments, and tracking.",
    version="1.0.0",
)

@app.get("/", tags=["Root"])
async def read_root():
    return {"message": "Welcome to Cab Management System"}

app.include_router(roles.router, prefix="/roles", tags=["Roles"])
app.include_router(bookings.router, prefix="/bookings", tags=["Bookings"])
app.include_router(tracking.router, prefix="/tracking", tags=["Tracking"])
app.include_router(payments.router, prefix="/payments", tags=["Payments"])
app.include_router(reports.router, prefix="/reports", tags=["Reports"])
