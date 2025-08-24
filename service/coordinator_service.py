from fastapi import FastAPI, Request
from agent.coordinator import CoordinatorAgent

app = FastAPI()
coordinator = CoordinatorAgent()


@app.post("/generate-report")
async def generate_report(request: Request):
    """
    Generate a comprehensive stock report by coordinating technical, sentiment, and fundamental experts.
    """
    request_data = await request.json()
    try:
        response = coordinator.run(request_data.get("query"))
        return {"status": "success", "result": response}
    except Exception as e:
        return {"status": "error", "message": str(e)}