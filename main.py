from fastapi import FastAPI
from pydantic import BaseModel
from sentiment import analyze_sentiment

app = FastAPI()

class PostRequest(BaseModel):
    post_text: str

@app.get("/")
def root():
    return {"message": "Sentiment Prediction API is running"}

@app.post("/analyze_post/")
def analyze_post(request: PostRequest):
    sentiment = analyze_sentiment(request.post_text)
    return {
        "post_text": request.post_text,
        "sentiment": sentiment
    }