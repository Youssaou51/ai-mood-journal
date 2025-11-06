from fastapi import FastAPI, HTTPException
from pydantic import BaseModel
from transformers import pipeline
from .responses import get_response_for

app = FastAPI(title="AI Mood Journal")

# Load the AI model once
sentiment_analyzer = pipeline("sentiment-analysis", model="distilbert-base-uncased-finetuned-sst-2-english")

# Input and Output schemas
class MoodInput(BaseModel):
    text: str

class MoodOutput(BaseModel):
    emotion: str
    score: float
    message: str

# Extra keyword detection for "stress" or "anger"
STRESS_WORDS = ["stress", "tired", "overwhelmed", "anxious"]
ANGER_WORDS = ["angry", "furious", "mad", "rage"]

def detect_emotion(text: str):
    text_lower = text.lower()

    if any(word in text_lower for word in STRESS_WORDS):
        return "stressed", 0.99
    if any(word in text_lower for word in ANGER_WORDS):
        return "angry", 0.99

    # Use AI model
    result = sentiment_analyzer(text[:512])[0]
    label, score = result["label"], float(result["score"])

    if label == "POSITIVE":
        return "happy", score
    elif label == "NEGATIVE":
        return "sad", score
    else:
        return "neutral", score

@app.post("/mood", response_model=MoodOutput)
async def analyze_mood(payload: MoodInput):
    if not payload.text.strip():
        raise HTTPException(status_code=400, detail="Text cannot be empty.")
    emotion, score = detect_emotion(payload.text)
    message = get_response_for(emotion)
    return {"emotion": emotion, "score": score, "message": message}

@app.get("/")
def root():
    return {"message": "Welcome to AI Mood Journal API 🧠"}
