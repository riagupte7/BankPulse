from sqlalchemy.orm import Session
from backend.app.repositories.customer_repository import CustomerRepository
from backend.app.schemas.report import ReportSummaryResponse

class ReportService:

    @staticmethod
    def get_summary(db: Session) -> ReportSummaryResponse:
        customers = CustomerRepository.get_all_customers_with_predictions(db)
        
        total_customers = len(customers)
        high_priority = len([c for c in customers if c.prediction and c.prediction.priority_score > 70])
        avg_priority = sum(c.prediction.priority_score for c in customers if c.prediction) / total_customers if total_customers else 0
        portfolio_value = sum(c.business_value for c in customers)
        revenue_opp = sum(c.prediction.potential_revenue for c in customers if c.prediction)
        
        health_dist = {"Healthy": 0, "Needs Attention": 0, "At Risk": 0}
        for c in customers:
            if c.prediction:
                if c.prediction.customer_health in health_dist:
                    health_dist[c.prediction.customer_health] += 1
                else:
                    health_dist["Needs Attention"] += 1

        return ReportSummaryResponse(
            total_customers=total_customers,
            high_priority_customers=high_priority,
            average_priority_score=avg_priority,
            portfolio_value=portfolio_value,
            revenue_opportunity=revenue_opp,
            customer_health_distribution=health_dist
        )
