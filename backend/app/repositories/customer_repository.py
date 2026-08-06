from sqlalchemy.orm import Session
from sqlalchemy import desc, asc
from typing import Tuple, List
import pandas as pd
from backend.app.models.customer import Customer
from backend.app.models.prediction import Prediction

class CustomerRepository:
    
    @staticmethod
    def get_all_customers_as_dataframe(db: Session) -> pd.DataFrame:
        """
        Retrieves all customers as a pandas DataFrame for ML processing.
        Uses yield_per to optimize memory scaling.
        """
        query = db.query(Customer).yield_per(1000)
        data = []
        for c in query:
            data.append({
                'c_id': c.c_id,
                'age': c.age,
                'account_type': c.account_type,
                'relationship_duration': c.relationship_duration,
                'salary_credits': c.salary_credits,
                'business_value': c.business_value,
                'complaint_count': c.complaint_count,
                'last_transaction_days': c.last_transaction_days,
                'last_login_days': c.last_login_days,
                'fd_maturity_days': c.fd_maturity_days
            })
        return pd.DataFrame(data)
        
    @staticmethod
    def get_customer_details(db: Session, customer_id: int) -> Customer:
        """
        Frontend-friendly retrieval of a customer. Because of SQLAlchemy relationships,
        the returned Customer object inherently contains .activities and .prediction.
        """
        return db.query(Customer).filter(Customer.c_id == customer_id).first()

    @staticmethod
    def get_customers_paginated(db: Session, search: str = None, sort: str = None, skip: int = 0, limit: int = 20) -> Tuple[int, List[Customer]]:
        query = db.query(Customer)
        
        if search:
            query = query.filter(Customer.full_name.ilike(f"%{search}%"))
            
        if sort:
            # Handle descending sort if prefixed with '-'
            if sort.startswith('-'):
                field = sort[1:]
                if hasattr(Customer, field):
                    query = query.order_by(desc(getattr(Customer, field)))
            else:
                if hasattr(Customer, sort):
                    query = query.order_by(asc(getattr(Customer, sort)))
                
        total = query.count()
        customers = query.offset(skip).limit(limit).all()
        return total, customers

    @staticmethod
    def get_opportunities(db: Session, opp_type: str) -> List[Customer]:
        query = db.query(Customer).join(Prediction)
        
        if opp_type == "high-value":
            query = query.order_by(desc(Customer.business_value)).limit(50)
        elif opp_type == "dormant":
            query = query.filter(Customer.last_login_days > 30).order_by(desc(Customer.last_login_days)).limit(50)
        elif opp_type == "churn":
            query = query.filter(Prediction.churn_risk > 50).order_by(desc(Prediction.churn_risk)).limit(50)
        elif opp_type == "cross-sell":
            query = query.filter(Customer.fd_maturity_days == 0).order_by(desc(Customer.salary_credits)).limit(50)
            
        return query.all()

    @staticmethod
    def get_all_customers_with_predictions(db: Session) -> List[Customer]:
        return db.query(Customer).join(Prediction).all()
