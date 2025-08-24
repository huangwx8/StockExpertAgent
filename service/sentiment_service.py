from fastapi import FastAPI, Request
from agent.sentiment_expert import SentimentExpert

app = FastAPI()
sentiment_expert = SentimentExpert()


@app.post("/analyze-sentiment")
async def analyze_sentiment(request: Request):
    """
    Analyze market sentiment for a given query (e.g., stock ticker).
    """
    request_data = await request.json()
    try:
        response = sentiment_expert.run(request_data.get("query"))
        return {"status": "success", "result": response}
    except Exception as e:
        return {"status": "error", "message": str(e)}
