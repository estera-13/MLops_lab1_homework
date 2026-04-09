from fastapi import FastAPI
from pydantic import BaseModel
from src.inference import SentimentModel

app = FastAPI()

model = SentimentModel()


class TextRequest(BaseModel):
    text: str


class PredictionResponse(BaseModel):
    prediction: str


@app.post("/predict", response_model=PredictionResponse)
def predict(request: TextRequest):
    result = model.predict(request.text)
    return {"prediction": result}
