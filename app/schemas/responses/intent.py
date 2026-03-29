from typing import List

from pydantic import BaseModel


class IntentResponse(BaseModel):
    text: str
    predicted_class: int
    confidence: float
    probabilities: List[List[float]]
