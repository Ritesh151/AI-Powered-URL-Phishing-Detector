from fastapi import APIRouter, HTTPException
from pydantic import BaseModel

from app.services.prediction_service import predict_phishing
from app.services.history_service import save_history

class PredictRequest(BaseModel):
    url: str

router = APIRouter()

@router.post("/predict")
async def predict(request: PredictRequest):
    try:
        result = predict_phishing(request.url)
        response = {
            "prediction": "phishing" if result["is_phishing"] else "safe",
            "confidence": result["confidence"],
            "features": result["features"]
        }
        save_history({"url": request.url, "result": response["prediction"], "confidence": response["confidence"]})
        return response
    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))
