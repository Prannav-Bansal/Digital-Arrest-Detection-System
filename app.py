from pathlib import Path

import joblib
from fastapi import FastAPI, HTTPException
from fastapi.responses import FileResponse
from fastapi.staticfiles import StaticFiles
from pydantic import BaseModel

from src.text_features import highlight_terms


MODEL_PATH = Path("models/scam_detector.joblib")

app = FastAPI(title="Digital Arrest Scam Detector")
app.mount("/static", StaticFiles(directory="static"), name="static")


class MessageInput(BaseModel):
    text: str


def load_model():
    if not MODEL_PATH.exists():
        raise HTTPException(
            status_code=503,
            detail="Model is not trained yet. Run python generate_dataset.py and python train_model.py.",
        )
    return joblib.load(MODEL_PATH)


@app.get("/")
def home():
    return FileResponse("static/index.html")


@app.get("/health")
def health():
    return {"status": "ok", "model_ready": MODEL_PATH.exists()}


@app.post("/predict")
def predict(payload: MessageInput):
    text = payload.text.strip()
    if not text:
        raise HTTPException(status_code=400, detail="Message text is required.")

    bundle = load_model()
    pipeline = bundle["pipeline"]
    label_names = bundle["labels"]

    probabilities = pipeline.predict_proba([text])[0]
    predicted_label = int(probabilities.argmax())
    suspicious_probability = float(probabilities[1])
    scam_probability = float(probabilities[2])
    risk_score = min(100, round((scam_probability * 100) + (suspicious_probability * 55)))

    if risk_score >= 71:
        risk_level = "High Risk"
        alert = "This message may be a digital arrest or financial scam. Do not respond, share OTPs, or send money."
    elif risk_score >= 31:
        risk_level = "Suspicious"
        alert = "This message contains warning signs. Verify through an official source before taking action."
    else:
        risk_level = "Safe"
        alert = "No major scam pattern was detected."

    return {
        "label": label_names[predicted_label],
        "risk_level": risk_level,
        "risk_score": risk_score,
        "alert": alert,
        "probabilities": {
            "safe": round(float(probabilities[0]), 4),
            "suspicious": round(suspicious_probability, 4),
            "scam": round(scam_probability, 4),
        },
        "highlighted_terms": highlight_terms(text),
    }

