from fastapi import APIRouter, Depends, Query
from sqlalchemy.orm import Session
from typing import List
from backend.app.core.database import SessionLocal
from backend.app.schemas.customer import CustomerSummarySchema
from backend.app.services.customer_service import CustomerService

router = APIRouter()

def get_db():
    db = SessionLocal()
    try:
        yield db
    finally:
        db.close()

@router.get("/", response_model=List[CustomerSummarySchema])
def get_opportunities(
    type: str = Query(..., description="Opportunity type: high-value, dormant, churn, cross-sell"),
    db: Session = Depends(get_db)
):
    return CustomerService.get_opportunities(db, type)
