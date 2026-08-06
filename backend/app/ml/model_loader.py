import os
import joblib

_model_pipeline = None

def get_model_pipeline():
    """
    Singleton loader to avoid loading the model multiple times in memory
    """
    global _model_pipeline
    if _model_pipeline is None:
        model_path = os.path.join(os.path.dirname(__file__), 'saved_models', 'random_forest.joblib')
        if os.path.exists(model_path):
            _model_pipeline = joblib.load(model_path)
    return _model_pipeline
