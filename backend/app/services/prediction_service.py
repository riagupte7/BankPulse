from backend.app.ml.predict import predict_priority_score

class PredictionService:
    
    @staticmethod
    def get_customer_priority(customer_data: dict) -> dict:
        """
        Receives raw customer data (dict), runs it through the ML pipeline,
        and returns the predicted score and confidence.
        
        As requested, this service does NOT generate recommendations
        or write anything back to the database.
        """
        score, confidence = predict_priority_score(customer_data)
        
        return {
            "priority_score": score,
            "confidence": confidence
        }
