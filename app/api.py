from fastapi import FastAPI
from pydantic import BaseModel

from app.graph.workflow import multi_agent_graph
from app.data.diagnostic_logs import DIAGNOSTIC_LOGS


app = FastAPI(title="Multi Agent Customer Support API")


# Frontend'den gelen müşteri talebinin veri modeli
class AnalyzeRequest(BaseModel):
    user_request: str


# Müşteri talebini analiz eden API endpoint'i
@app.post("/analyze")
def analyze(request: AnalyzeRequest):

    result = multi_agent_graph.invoke(
        {
            "user_request": request.user_request,
            "diagnostic_logs": DIAGNOSTIC_LOGS,
        }
    )

    return result