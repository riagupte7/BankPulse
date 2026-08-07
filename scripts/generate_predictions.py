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
        
        # Health mapping based on Priority Score
        if priority_score > 70:
            health = "At Risk"
            churn_risk = min(100.0, priority_score + 10)
            dormancy_risk = min(100.0, (c.last_login_days / 30.0) * 100)
        elif priority_score > 40:
            health = "Needs Attention"
            churn_risk = priority_score - 10
            dormancy_risk = min(100.0, (c.last_login_days / 30.0) * 80)
        else:
            health = "Healthy"
            churn_risk = max(0.0, priority_score - 20)
            dormancy_risk = min(100.0, (c.last_login_days / 30.0) * 50)
            
        # Deterministic Business Rules for AI Recommendation
        issues = []
        actions = []
        
        if c.complaint_count >= 2:
            issues.append(f"escalated service requests ({c.complaint_count} active)")
            actions.append("Prioritize immediate complaint resolution callback")
            
        if 0 < c.fd_maturity_days <= 30:
            issues.append(f"impending term deposit maturity ({c.fd_maturity_days} days)")
            actions.append("Offer preferential retention rates for maturing deposit")
            
        if c.last_transaction_days > 45 or dormancy_risk > 70:
            issues.append("sustained transaction dormancy")
            actions.append("Initiate re-engagement outreach with pre-approved credit offers")
            
        if c.salary_credits == 0 and c.business_value > 50000:
            issues.append("missing primary income routing despite high balances")
            actions.append("Pitch salary account conversion and wealth management tier upgrade")
            
        if not issues:
            if health == "Healthy":
                explanation = "Account exhibits stable liquidity inflows and consistent digital engagement."
                next_action = "Maintain standard relationship cadence; evaluate for premium card cross-sell."
            else:
                explanation = "General profile deterioration detected across secondary engagement channels."
                next_action = "Schedule standard portfolio review."
        else:
            if len(issues) == 1:
                explanation = f"Account flagged primarily due to {issues[0]}."
            else:
                explanation = f"Profile exhibits multiple risk vectors: {issues[0]} alongside {issues[1]}."
            next_action = f"{actions[0]}."
            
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
