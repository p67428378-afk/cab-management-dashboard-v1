from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.orm import Session
from .. import models, schemas
from ..database import get_db

router = APIRouter()

@router.post("/process", response_model=schemas.Payment)
def process_payment(payment: schemas.PaymentCreate, db: Session = Depends(get_db)):
    # In a real app, this would integrate with a payment gateway
    # For now, we'll just mark it as completed
    db_payment = models.Payment(**payment.model_dump(), status="completed")
    db.add(db_payment)
    db.commit()
    db.refresh(db_payment)
    return db_payment
