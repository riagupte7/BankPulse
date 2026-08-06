from pydantic import BaseModel
from typing import List
from backend.app.schemas.customer import CustomerSummarySchema

class KPICards(BaseModel):
    total_customers: int
    total_portfolio_value: float
    avg_priority_score: float
    at_risk_count: int

class PortfolioHealth(BaseModel):
    healthy: int
    needs_attention: int
    at_risk: int

class DashboardResponse(BaseModel):
    ai_morning_brief: str
    kpi_cards: KPICards
    portfolio_health: PortfolioHealth
    top_priority_customers: List[CustomerSummarySchema]
    recent_recommendations: List[dict] # Simplified for MVP
