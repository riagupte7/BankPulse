from sqlalchemy import Column, Integer, String, Float, DateTime, ForeignKey, Text
from sqlalchemy.orm import relationship
from datetime import datetime
from backend.app.core.database import Base

class Prediction(Base):
    __tablename__ = "predictions"

    pred_id = Column(Integer, primary_key=True, index=True)
    c_id = Column(Integer, ForeignKey("customers.c_id"), unique=True)
    priority_score = Column(Float)
    customer_health = Column(String)
    churn_risk = Column(Float)
    dormancy_risk = Column(Float)
    confidence = Column(Float)
    next_best_action = Column(String)
    ai_explanation = Column(Text)
    potential_revenue = Column(Float)
    predicted_at = Column(DateTime, default=datetime.utcnow)

    customer = relationship("Customer", back_populates="prediction")
