import pandas as pd
from sqlalchemy.orm import Session
from backend.app.repositories.customer_repository import CustomerRepository
from backend.app.core.database import SessionLocal

def load_training_data() -> pd.DataFrame:
    """
    Loads raw customer data from the database into a pandas DataFrame.
    """
    db: Session = SessionLocal()
    try:
        df = CustomerRepository.get_all_customers_as_dataframe(db)
        return df
    finally:
        db.close()
