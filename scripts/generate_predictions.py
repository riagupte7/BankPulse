import sys
import os

sys.path.append(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))

from backend.app.core.database import SessionLocal
from backend.app.models.customer import Customer
from backend.app.models.prediction import Prediction
from backend.app.services.prediction_service import PredictionService

def generate_predictions():
    db = SessionLocal()
    
    print("Fetching customers...")
    customers = db.query(Customer).all()
    
    print(f"Generating predictions for {len(customers)} customers...")
    
    # We will also implement a mock business rule engine here to populate 
    # churn_risk, dormancy_risk, next_best_action, ai_explanation, potential_revenue
    # as these are required by the details drawer and the ML model only outputs priority_score.
    
    for c in customers:
        customer_data = {
            'age': c.age,
            'account_type': c.account_type,
            'relationship_duration': c.relationship_duration,
            'salary_credits': c.salary_credits,
            'business_value': c.business_value,
            'complaint_count': c.complaint_count,
            'last_transaction_days': c.last_transaction_days,
            'last_login_days': c.last_login_days,
            'fd_maturity_days': c.fd_maturity_days
        }
        
        ml_result = PredictionService.get_customer_priority(customer_data)
        priority_score = ml_result['priority_score']
        confidence = ml_result['confidence']
        
        # Heuristics based on score for other fields (until we build a real rules engine in Phase 5)
        if priority_score > 70:
            health = "At Risk"
            churn_risk = min(100, priority_score + 10)
            dormancy_risk = min(100, (c.last_login_days / 30) * 100)
            next_action = "Schedule Retention Call immediately."
            explanation = "High priority due to recent complaints and lack of activity."
        elif priority_score > 40:
            health = "Needs Attention"
            churn_risk = priority_score - 10
            dormancy_risk = min(100, (c.last_login_days / 30) * 80)
            next_action = "Send personalized cross-sell offer."
            explanation = "Customer is moderately active. Opportunity for cross-selling FD."
        else:
            health = "Healthy"
            churn_risk = max(0, priority_score - 20)
            dormancy_risk = min(100, (c.last_login_days / 30) * 50)
            next_action = "No immediate action required."
            explanation = "Customer is highly engaged and maintaining balance."
            
        # Check if they already have a prediction
        existing_pred = db.query(Prediction).filter(Prediction.c_id == c.c_id).first()
        
        if existing_pred:
            existing_pred.priority_score = priority_score
            existing_pred.confidence = confidence
            existing_pred.customer_health = health
            existing_pred.churn_risk = churn_risk
            existing_pred.dormancy_risk = dormancy_risk
            existing_pred.next_best_action = next_action
            existing_pred.ai_explanation = explanation
            existing_pred.potential_revenue = c.business_value * 0.05 # Mock potential
        else:
            new_pred = Prediction(
                c_id=c.c_id,
                priority_score=priority_score,
                confidence=confidence,
                customer_health=health,
                churn_risk=churn_risk,
                dormancy_risk=dormancy_risk,
                next_best_action=next_action,
                ai_explanation=explanation,
                potential_revenue=c.business_value * 0.05
            )
            db.add(new_pred)
            
    db.commit()
    db.close()
    print("Predictions successfully saved to database.")

if __name__ == "__main__":
    generate_predictions()
