from app.ml.model_loader import load_model
from app.services.feature_extractor import FEATURE_NAMES, extract_features

def predict_phishing(url: str) -> dict:
    model = load_model()
    features_list = extract_features(url)
    prediction = model.predict([features_list])[0]
    probability = model.predict_proba([features_list])[0]
    confidence = float(max(probability))
    result = {
        "url": url,
        "is_phishing": bool(prediction),
        "confidence": confidence,
        "features": dict(zip(FEATURE_NAMES, features_list)),
    }
    return result
