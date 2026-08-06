import pandas as pd
from sklearn.compose import ColumnTransformer
from sklearn.preprocessing import StandardScaler, OneHotEncoder

# Priority Score Weights
WEIGHT_BUSINESS_VALUE = 20
WEIGHT_TX_INACTIVITY = 15
WEIGHT_LOGIN_INACTIVITY = 10
WEIGHT_COMPLAINTS = 20
WEIGHT_FD_MATURITY_SOON = 20
WEIGHT_FD_MATURITY_LATER = 10
WEIGHT_SALARY_CREDIT_ZERO = 15
WEIGHT_SALARY_CREDIT_LOW = 5

def calculate_priority_score(row: pd.Series) -> float:
    """
    Deterministic rule-based score calculation for training target.
    Scale: 0-100
    """
    score = 0
    
    # 1. Business Value
    bv_points = min((row['business_value'] / 100000) * WEIGHT_BUSINESS_VALUE, WEIGHT_BUSINESS_VALUE)
    score += bv_points
    
    # 2. Inactivity
    tx_points = min((row['last_transaction_days'] / 90) * WEIGHT_TX_INACTIVITY, WEIGHT_TX_INACTIVITY)
    login_points = min((row['last_login_days'] / 30) * WEIGHT_LOGIN_INACTIVITY, WEIGHT_LOGIN_INACTIVITY)
    score += tx_points + login_points
    
    # 3. Complaints
    complaint_points = min((row['complaint_count'] / 5) * WEIGHT_COMPLAINTS, WEIGHT_COMPLAINTS)
    score += complaint_points
    
    # 4. FD Maturity
    fd = row['fd_maturity_days']
    if 0 < fd <= 30:
        score += WEIGHT_FD_MATURITY_SOON
    elif 30 < fd <= 90:
        score += WEIGHT_FD_MATURITY_LATER
        
    # 5. Salary Credits
    if row['salary_credits'] == 0:
        score += WEIGHT_SALARY_CREDIT_ZERO
    elif row['salary_credits'] < 20000:
        score += WEIGHT_SALARY_CREDIT_LOW
        
    return min(score, 100.0)

def get_preprocessing_pipeline() -> tuple[ColumnTransformer, list, list]:
    """
    Returns a scikit-learn ColumnTransformer for preprocessing the specific features,
    along with lists of numeric and categorical feature names.
    """
    numeric_features = [
        'age', 'relationship_duration', 'salary_credits', 
        'business_value', 'complaint_count', 'last_transaction_days', 
        'last_login_days', 'fd_maturity_days'
    ]
    categorical_features = ['account_type']
    
    preprocessor = ColumnTransformer(
        transformers=[
            ('num', StandardScaler(), numeric_features),
            ('cat', OneHotEncoder(handle_unknown='ignore'), categorical_features)
        ])
        
    return preprocessor, numeric_features, categorical_features
