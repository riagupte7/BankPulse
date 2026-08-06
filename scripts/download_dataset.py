import pandas as pd
import random
import os

def create_mock_kaggle_dataset():
    data = []
    geographies = ['France', 'Spain', 'Germany']
    genders = ['Male', 'Female']
    
    for i in range(1, 501):
        data.append({
            'RowNumber': i,
            'CustomerId': 15600000 + i,
            'Surname': f'Smith{i}',
            'CreditScore': random.randint(400, 850),
            'Geography': random.choice(geographies),
            'Gender': random.choice(genders),
            'Age': random.randint(18, 80),
            'Tenure': random.randint(0, 10),
            'Balance': round(random.uniform(0, 200000), 2),
            'NumOfProducts': random.randint(1, 4),
            'HasCrCard': random.choice([0, 1]),
            'IsActiveMember': random.choice([0, 1]),
            'EstimatedSalary': round(random.uniform(10000, 200000), 2),
            'Exited': random.choice([0, 1])
        })
        
    df = pd.DataFrame(data)
    
    # Save to the datasets folder
    out_path = os.path.join(os.path.dirname(os.path.dirname(__file__)), 'datasets', 'Churn_Modelling.csv')
    df.to_csv(out_path, index=False)
    print(f"Created dataset at {out_path}")

if __name__ == "__main__":
    create_mock_kaggle_dataset()
