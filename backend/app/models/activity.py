from sqlalchemy import Column, Integer, String, DateTime, ForeignKey
from sqlalchemy.orm import relationship
from datetime import datetime
from backend.app.core.database import Base

class CustomerActivity(Base):
    __tablename__ = "customer_activity"

    ca_id = Column(Integer, primary_key=True, index=True)
    c_id = Column(Integer, ForeignKey("customers.c_id"))
    activity_type = Column(String, index=True) # Transaction, Login, Complaint, Call
    description = Column(String)
    activity_date = Column(DateTime, default=datetime.utcnow)

    customer = relationship("Customer", back_populates="activities")
