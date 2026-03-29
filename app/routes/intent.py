from fastapi import APIRouter, Request

from app.config import DEVICE
from app.schemas.requests.intent import IntentRequest
from app.schemas.responses.intent import IntentResponse
from app.utils.predictor import predict_intent

router = APIRouter()


@router.post("/predict", response_model=IntentResponse)
def predict(request_data: IntentRequest, request_context: Request):
    tokenizer = request_context.app.state.tokenizer
    model = request_context.app.state.model

    intent, confidence, probabilities = predict_intent(
        text=request_data.text,
        tokenizer=tokenizer,
        model=model,
        device=DEVICE
    )

    return IntentResponse(
        text=request_data.text,
        predicted_class=intent,
        confidence=confidence,
        probabilities=probabilities
    )
