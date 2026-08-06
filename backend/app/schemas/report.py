from pydantic import BaseModel

class ReportSummaryResponse(BaseModel):
    total_customers: int
    high_priority_customers: int
    average_priority_score: float
    portfolio_value: float
    revenue_opportunity: float
    customer_health_distribution: dict
