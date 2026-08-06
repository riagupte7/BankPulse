from fastapi import APIRouter, Depends
from sqlalchemy.orm import Session
from backend.app.core.database import SessionLocal
from backend.app.schemas.dashboard import DashboardResponse
from backend.app.services.dashboard_service import DashboardService

router = APIRouter()

def get_db():
    db = SessionLocal()
    try:
        yield db
    finally:
        db.close()

@router.get("/", response_model=DashboardResponse)
def get_dashboard(db: Session = Depends(get_db)):
    return DashboardService.get_dashboard_data(db)
