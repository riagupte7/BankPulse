from sqlalchemy.orm import Session
from backend.app.repositories.customer_repository import CustomerRepository
from backend.app.schemas.dashboard import DashboardResponse, KPICards, PortfolioHealth
from backend.app.schemas.customer import CustomerSummarySchema

class DashboardService:

    @staticmethod
    def get_dashboard_data(db: Session) -> DashboardResponse:
        customers = CustomerRepository.get_all_customers_with_predictions(db)
        
        total_customers = len(customers)
        total_portfolio_value = sum(c.business_value for c in customers)
        avg_priority_score = sum(c.prediction.priority_score for c in customers if c.prediction) / total_customers if total_customers else 0
        
        healthy = 0
        needs_attention = 0
        at_risk = 0
        
        for c in customers:
            if c.prediction:
                if c.prediction.customer_health == "Healthy":
                    healthy += 1
                elif c.prediction.customer_health == "Needs Attention":
                    needs_attention += 1
                else:
                    at_risk += 1
                    
        # Sort by priority score to get top 5
        sorted_customers = sorted(
            [c for c in customers if c.prediction], 
            key=lambda x: x.prediction.priority_score, 
            reverse=True
        )
        top_priority = sorted_customers[:5]
        
        top_summaries = [CustomerSummarySchema(customer=c, prediction=c.prediction) for c in top_priority]
        
        # Recent recommendations (mocking for MVP as per API spec "Recent Recommendations")
        recent_recs = []
        for c in top_priority[:3]:
            if c.prediction and c.prediction.next_best_action:
                recent_recs.append({
                    "c_id": c.c_id,
                    "customer_name": c.full_name,
                    "action": c.prediction.next_best_action
                })

        brief = f"Welcome back Ria. Your portfolio of {total_customers} customers is valued at ₹{total_portfolio_value / 100000:,.2f} Lakh. You have {at_risk} customers requiring immediate attention."

        return DashboardResponse(
            ai_morning_brief=brief,
            kpi_cards=KPICards(
                total_customers=total_customers,
                total_portfolio_value=total_portfolio_value,
                avg_priority_score=avg_priority_score,
                at_risk_count=at_risk
            ),
            portfolio_health=PortfolioHealth(
                healthy=healthy,
                needs_attention=needs_attention,
                at_risk=at_risk
            ),
            top_priority_customers=top_summaries,
            recent_recommendations=recent_recs
        )
