from fastapi import FastAPI, Request
from agent.fundamental_expert import FundamentalExpert

app = FastAPI()

# Initialize the FundamentalExpert
fundamental_expert = FundamentalExpert()


@app.post("/analyze-fundamental")
async def analyze_fundamental(request: Request):
    """
    Analyze the fundamental aspects of a stock based on the given query.
    """
    request_data = await request.json()
    try:
        response = fundamental_expert.run(request_data.get("query"))
        return {"status": "success", "result": response}
    except Exception as e:
        return {"status": "error", "message": str(e)}
