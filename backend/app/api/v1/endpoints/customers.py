from fastapi import APIRouter, Depends, Query
from sqlalchemy.orm import Session
from backend.app.core.database import SessionLocal
from backend.app.schemas.customer import CustomerListResponse, CustomerDetailsResponse
from backend.app.services.customer_service import CustomerService

router = APIRouter()

def get_db():
    db = SessionLocal()
    try:
        yield db
    finally:
        db.close()

@router.get("/", response_model=CustomerListResponse)
def get_customers(
    search: str = Query(None, description="Search by customer name"),
    sort: str = Query(None, description="Sort field (e.g. priority_score or -priority_score)"),
    page: int = Query(1, ge=1, description="Page number"),
    limit: int = Query(20, ge=1, le=100, description="Items per page"),
    db: Session = Depends(get_db)
):
    return CustomerService.get_customers(db, search, sort, page, limit)

@router.get("/{c_id}", response_model=CustomerDetailsResponse)
def get_customer_details(c_id: int, db: Session = Depends(get_db)):
    return CustomerService.get_customer_details(db, c_id)
