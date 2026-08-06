import sys
import os

# Add the project root to the python path so imports work correctly
sys.path.append(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))

from backend.app.core.database import engine, Base
# Import all models to ensure they are registered with SQLAlchemy Base metadata
from backend.app.models import Customer, CustomerActivity, Prediction 

def init_db():
    print("Initializing Database...")
    # This will create bankpulse.db in the root since our engine URL is "sqlite:///./bankpulse.db"
    Base.metadata.create_all(bind=engine)
    print("Database tables created successfully in bankpulse.db")

if __name__ == "__main__":
    init_db()
