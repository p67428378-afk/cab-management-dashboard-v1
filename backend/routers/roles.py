from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.orm import Session
from typing import List

from .. import models, schemas
from ..database import get_db

router = APIRouter()

@router.post("/", response_model=schemas.Role)
def create_role(role: schemas.RoleCreate, db: Session = Depends(get_db)):
    db_role = models.Role(name=role.name, permissions=",".join(role.permissions))
    db.add(db_role)
    db.commit()
    db.refresh(db_role)
    # Convert permissions string back to list for the response model
    db_role.permissions = role.permissions # Use the original list from the request
    return db_role

@router.get("/", response_model=List[schemas.Role])
def read_roles(skip: int = 0, limit: int = 100, db: Session = Depends(get_db)):
    roles = db.query(models.Role).offset(skip).limit(limit).all()
    for role in roles:
        role.permissions = role.permissions.split(",") if role.permissions else []
    return roles
