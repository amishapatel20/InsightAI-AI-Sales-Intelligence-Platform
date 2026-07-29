from pydantic import BaseModel
from typing import Any


class AIResponse(BaseModel):
    success: bool
    message: str
    data: Any


class ChatRequest(BaseModel):
    question: str
    year: str = "All"
    region: str = "All"
    category: str = "All"
    segment: str = "All"


class ChartExplanationRequest(BaseModel):
    chart_name: str
    chart_data: list