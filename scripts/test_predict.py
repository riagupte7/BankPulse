import sys
import os

sys.path.append(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))

from backend.app.services.prediction_service import PredictionService

def test():
    customer_data = {
        'age': 35,
        'account_type': 'Savings',
        'relationship_duration': 5,
        'salary_credits': 50000,
        'business_value': 100000,
        'complaint_count': 1,
        'last_transaction_days': 10,
        'last_login_days': 2,
        'fd_maturity_days': 0
    }
    
    result = PredictionService.get_customer_priority(customer_data)
    print("Prediction Service Result:", result)

if __name__ == "__main__":
    test()
