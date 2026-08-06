import pandas as pd
import numpy as np
from backend.app.ml.model_loader import get_model_pipeline

def predict_priority_score(customer_data: dict) -> tuple[float, float]:
    """
    Takes raw customer data, passes it through the preprocessing and RF pipeline, 
    and returns a predicted Priority Score and Model Confidence.
    """
    pipeline = get_model_pipeline()
    if pipeline is None:
        raise RuntimeError("ML Pipeline is not loaded. Train the model first.")
        
    df = pd.DataFrame([customer_data])
    
    # Predict using the full pipeline
    predicted_score = pipeline.predict(df)[0]
    
    # Calculate confidence using the standard deviation across all trees
    rf = pipeline.named_steps['regressor']
    preprocessor = pipeline.named_steps['preprocessor']
    
    X_processed = preprocessor.transform(df)
    
    tree_predictions = [tree.predict(X_processed)[0] for tree in rf.estimators_]
    std_dev = np.std(tree_predictions)
    
    # Lower std dev means higher confidence. 
    # Since score is out of 100, we use a simple heuristic to map std_dev to a %
    confidence = max(0, min(100, 100 - (std_dev * 2.5))) 
    
    return float(predicted_score), float(confidence)
