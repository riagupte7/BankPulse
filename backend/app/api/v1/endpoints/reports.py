from fastapi import APIRouter, Depends
from sqlalchemy.orm import Session
from backend.app.core.database import SessionLocal
from backend.app.schemas.report import ReportSummaryResponse
from backend.app.services.report_service import ReportService

router = APIRouter()

def get_db():
    db = SessionLocal()
    try:
        yield db
    finally:
        db.close()

@router.get("/summary", response_model=ReportSummaryResponse)
def get_report_summary(db: Session = Depends(get_db)):
    return ReportService.get_summary(db)
