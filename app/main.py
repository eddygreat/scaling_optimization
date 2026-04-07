import time
from functools import lru_cache
from fastapi import FastAPI
from pydantic import BaseModel

app = FastAPI(title="AI Model Service", version="1.0.0")

class PredictionRequest(BaseModel):
    text: str

class PredictionResponse(BaseModel):
    prediction: str
    confidence: float
    processing_time: float

def simulated_inference(text: str) -> str:
    """Mock an AI model inference by waiting for a bit based on text length."""
    # Simulate computation time (e.g. at least 1.5 seconds)
    time.sleep(1.5)
    
    # Very simple mock logic
    if "good" in text.lower() or "awesome" in text.lower():
        return "Positive"
    elif "bad" in text.lower() or "terrible" in text.lower():
        return "Negative"
    else:
        return "Neutral"

# A basic un-cached endpoint
@app.post("/predict", response_model=PredictionResponse)
def predict(request: PredictionRequest):
    start_time = time.time()
    
    # Run our heavy "AI" logic
    pred = simulated_inference(request.text)
    
    end_time = time.time()
    
    return PredictionResponse(
        prediction=pred,
        confidence=0.85, # mock static confidence
        processing_time=round(end_time - start_time, 4)
    )

# A cached endpoint using python's lru_cache for performance optimization
@lru_cache(maxsize=100)
def cached_inference(text: str) -> str:
    """Returns the same mock inference, but the result is cached by input text."""
    return simulated_inference(text)

@app.post("/predict_cached", response_model=PredictionResponse)
def predict_cached(request: PredictionRequest):
    start_time = time.time()
    
    # Run the cached logic
    pred = cached_inference(request.text)
    
    end_time = time.time()
    
    return PredictionResponse(
        prediction=pred,
        confidence=0.85, # mock static confidence
        processing_time=round(end_time - start_time, 4)
    )

@app.get("/health")
def health_check():
    return {"status": "healthy"}
