import sys
import os
import random
from datetime import datetime, timedelta

# Add the project root to the python path so imports work correctly
sys.path.append(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))

import pandas as pd
from faker import Faker
from backend.app.core.database import SessionLocal
from backend.app.models import Customer, CustomerActivity

fake = Faker()

def seed_database():
    dataset_path = os.path.join(os.path.dirname(os.path.dirname(__file__)), "datasets", "Churn_Modelling.csv")
    
    if not os.path.exists(dataset_path):
        print(f"Error: Dataset not found at {dataset_path}")
        print("Please place the actual Kaggle 'Churn_Modelling.csv' file in the 'datasets' folder and run this script again.")
        return

    print(f"Reading dataset from {dataset_path}...")
    df = pd.read_csv(dataset_path)
    
    # We will seed up to 500 customers
    df = df.head(500)
    
    db = SessionLocal()
    
    print("Seeding Customers and Activities...")
    
    for index, row in df.iterrows():
        # Kaggle Dataset mapping
        # Gender and Age are explicitly expected from the Kaggle dataset. If not found for any reason, fallback gracefully.
        gender = row['Gender'] if 'Gender' in row else random.choice(['Male', 'Female'])
        age = int(row['Age']) if 'Age' in row else random.randint(18, 80)
        
        # Determine the name based on gender using Faker
        full_name = fake.name_male() if gender == 'Male' else fake.name_female()
        
        branch = random.choice(['Mumbai', 'Pune', 'Delhi', 'Bangalore', 'Chennai', 'Hyderabad', 'Kolkata', 'Ahmedabad'])
        
        customer = Customer(
            full_name=full_name,
            age=age,
            gender=gender,
            email=fake.unique.email(),
            phone=fake.phone_number(),
            branch=branch,
            relationship_manager="Ria Gupte", # Single user RM as per MVP
            account_type=random.choice(['Savings', 'Current']),
            relationship_duration=int(row.get('Tenure', random.randint(1, 10))),
            business_value=float(row.get('Balance', random.uniform(1000, 100000))),
            salary_credits=float(row.get('EstimatedSalary', random.uniform(20000, 200000))),
            fd_maturity_days=random.randint(0, 365) if random.random() > 0.5 else 0,
            complaint_count=random.randint(0, 5),
            last_transaction_days=random.randint(1, 90),
            last_login_days=random.randint(1, 30),
            created_at=datetime.utcnow() - timedelta(days=random.randint(100, 1000))
        )
        db.add(customer)
        db.commit() 
        db.refresh(customer)
        
        # Generate 3 to 10 logical activity records for this customer
        num_activities = random.randint(3, 10)
        activity_types = ['Transaction', 'Login', 'Complaint', 'Call']
        
        for _ in range(num_activities):
            act_type = random.choice(activity_types)
            
            # Use logical temporal constraints for activities
            if act_type == 'Transaction':
                days_ago = random.randint(customer.last_transaction_days, customer.last_transaction_days + 60)
                desc = f"Transaction of INR {random.randint(100, 10000)}"
            elif act_type == 'Login':
                days_ago = random.randint(customer.last_login_days, customer.last_login_days + 30)
                desc = "User logged into mobile banking app"
            elif act_type == 'Complaint':
                days_ago = random.randint(1, 180)
                desc = "Customer raised a service request"
            else:
                days_ago = random.randint(1, 90)
                desc = "RM attempted to contact customer"
                
            activity = CustomerActivity(
                c_id=customer.c_id,
                activity_type=act_type,
                description=desc,
                activity_date=datetime.utcnow() - timedelta(days=days_ago)
            )
            db.add(activity)
            
    db.commit()
    db.close()
    
    print("Database seeding completed successfully. Populated Customers and CustomerActivity tables.")

if __name__ == "__main__":
    seed_database()
