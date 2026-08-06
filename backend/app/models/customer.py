from sqlalchemy import Column, Integer, String, Float, DateTime
from sqlalchemy.orm import relationship
from datetime import datetime
from backend.app.core.database import Base

class Customer(Base):
    __tablename__ = "customers"

    c_id = Column(Integer, primary_key=True, index=True)
    full_name = Column(String, index=True)
    age = Column(Integer)
    gender = Column(String)
    email = Column(String, unique=True, index=True)
    phone = Column(String)
    branch = Column(String)
    relationship_manager = Column(String)
    account_type = Column(String)
    relationship_duration = Column(Integer)
    business_value = Column(Float)
    salary_credits = Column(Float)
    fd_maturity_days = Column(Integer)
    complaint_count = Column(Integer)
    last_transaction_days = Column(Integer)
    last_login_days = Column(Integer)
    created_at = Column(DateTime, default=datetime.utcnow)

    # Relationships
    activities = relationship("CustomerActivity", back_populates="customer", cascade="all, delete-orphan")
    prediction = relationship("Prediction", back_populates="customer", uselist=False, cascade="all, delete-orphan")
