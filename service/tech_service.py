from fastapi import FastAPI, Request
from agent.tech_expert import TechExpert

app = FastAPI()
tech_expert = TechExpert()


@app.post("/analyze-technical")
async def analyze_technical(request: Request):
    """
    Perform technical analysis for a given query (e.g., stock ticker).
    """
    request_data = await request.json()
    try:
        response = tech_expert.run(request_data.get("query"))
        return {"status": "success", "result": response}
    except Exception as e:
        return {"status": "error", "message": str(e)}
