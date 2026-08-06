from pydantic import BaseModel
from typing import List, Optional
from datetime import datetime

class CustomerActivitySchema(BaseModel):
    ca_id: int
    activity_type: str
    description: str
    activity_date: datetime

    class Config:
        from_attributes = True

class PredictionSchema(BaseModel):
    priority_score: float
    customer_health: str
    churn_risk: float
    dormancy_risk: float
    confidence: float
    next_best_action: str
    ai_explanation: str
    potential_revenue: float
    predicted_at: datetime

    class Config:
        from_attributes = True

class CustomerProfileSchema(BaseModel):
    c_id: int
    full_name: str
    age: int
    gender: str
    email: str
    phone: str
    branch: str
    relationship_manager: str
    account_type: str
    relationship_duration: int
    business_value: float
    salary_credits: float
    fd_maturity_days: int
    complaint_count: int
    last_transaction_days: int
    last_login_days: int
    created_at: datetime

    class Config:
        from_attributes = True

class CustomerSummarySchema(BaseModel):
    customer: CustomerProfileSchema
    prediction: Optional[PredictionSchema]

class CustomerListResponse(BaseModel):
    total: int
    page: int
    limit: int
    data: List[CustomerSummarySchema]

class CustomerDetailsResponse(BaseModel):
    customer: CustomerProfileSchema
    prediction: Optional[PredictionSchema]
    activities: List[CustomerActivitySchema]
