from pydantic import BaseModel, Field
from typing import Dict

class PredictionResponse(BaseModel):
    predicted_insurance_category: str = Field(..., description="The predicted insurance category for the user")
    # class_probabilities: Dict[str, float] = Field(..., description="The probabilities for each insurance category")
    # confidence: float = Field(..., description="The confidence score of the prediction")


