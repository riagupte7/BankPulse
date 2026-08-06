import sys
import os

sys.path.append(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))

from backend.app.core.database import SessionLocal
from backend.app.models import Customer, CustomerActivity, Prediction

def verify():
    db = SessionLocal()
    
    # 1. Customers count
    customer_count = db.query(Customer).count()
    print(f"Total Customers: {customer_count}")
    
    # 2. Activity count
    activity_count = db.query(CustomerActivity).count()
    print(f"Total Activities: {activity_count}")
    
    # 3. Prediction count
    prediction_count = db.query(Prediction).count()
    print(f"Total Predictions: {prediction_count}")
    
    # 4. Example customer
    customer = db.query(Customer).first()
    if customer:
        print("\n--- Example Customer ---")
        print(f"Name: {customer.full_name}, Age: {customer.age}, Branch: {customer.branch}")
        print(f"Business Value: {customer.business_value}, Salary Credits: {customer.salary_credits}")
        print(f"Last Transaction Days: {customer.last_transaction_days}, Last Login Days: {customer.last_login_days}")
        
        print("\n--- Related Activities ---")
        for act in customer.activities:
            print(f"- {act.activity_date.strftime('%Y-%m-%d')}: [{act.activity_type}] {act.description}")
            
    db.close()

if __name__ == "__main__":
    verify()
