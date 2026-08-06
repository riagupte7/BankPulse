import sys
import os
import pandas as pd
import numpy as np
from sklearn.model_selection import train_test_split
from sklearn.ensemble import RandomForestRegressor
from sklearn.metrics import mean_absolute_error, mean_squared_error, r2_score
from sklearn.pipeline import Pipeline
import joblib

sys.path.append(os.path.dirname(os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))))

from backend.app.ml.preprocessing import load_training_data
from backend.app.ml.feature_engineering import calculate_priority_score, get_preprocessing_pipeline

def train_model():
    print("Loading data from database...")
    df = load_training_data()
    
    print("Calculating deterministic Priority Score target...")
    df['priority_score'] = df.apply(calculate_priority_score, axis=1)
    
    # Features as strictly defined in documentation
    features = [
        'age', 'account_type', 'relationship_duration', 'salary_credits',
        'business_value', 'complaint_count', 'last_transaction_days',
        'last_login_days', 'fd_maturity_days'
    ]
    
    X = df[features]
    y = df['priority_score']
    
    X_train, X_test, y_train, y_test = train_test_split(X, y, test_size=0.2, random_state=42)
    
    print("Building model pipeline...")
    preprocessor, num_cols, cat_cols = get_preprocessing_pipeline()
    
    pipeline = Pipeline(steps=[
        ('preprocessor', preprocessor),
        ('regressor', RandomForestRegressor(n_estimators=100, random_state=42))
    ])
    
    print("Training Random Forest Regressor Pipeline...")
    pipeline.fit(X_train, y_train)
    
    print("Evaluating model...")
    y_pred = pipeline.predict(X_test)
    
    mae = mean_absolute_error(y_test, y_pred)
    rmse = np.sqrt(mean_squared_error(y_test, y_pred))
    r2 = r2_score(y_test, y_pred)
    
    print(f"\n--- Model Evaluation ---")
    print(f"MAE:  {mae:.4f}")
    print(f"RMSE: {rmse:.4f}")
    print(f"R²:   {r2:.4f}")
    
    print("\n--- Feature Importances ---")
    rf_model = pipeline.named_steps['regressor']
    importances = rf_model.feature_importances_
    
    cat_encoder = pipeline.named_steps['preprocessor'].named_transformers_['cat']
    cat_feature_names = cat_encoder.get_feature_names_out(cat_cols)
    
    all_feature_names = num_cols + list(cat_feature_names)
    
    feature_importance_df = pd.DataFrame({
        'Feature': all_feature_names,
        'Importance': importances
    }).sort_values(by='Importance', ascending=False)
    
    for _, row in feature_importance_df.iterrows():
        print(f"{row['Feature']}: {row['Importance']:.4f}")
        
    print("\nSaving complete pipeline (preprocessing + model)...")
    models_dir = os.path.join(os.path.dirname(__file__), 'saved_models')
    os.makedirs(models_dir, exist_ok=True)
    model_path = os.path.join(models_dir, 'random_forest.joblib')
    joblib.dump(pipeline, model_path)
    
    print(f"Pipeline successfully saved to {model_path}")

if __name__ == "__main__":
    train_model()
