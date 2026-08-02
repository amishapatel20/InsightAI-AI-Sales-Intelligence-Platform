from pydantic import BaseModel, Field
from typing import Any


class AIResponse(BaseModel):
    success: bool
    message: str
    data: Any


class ChatRequest(BaseModel):
    question: str = Field(min_length=3, max_length=1_000)
    year: str = "All"
    region: str = "All"
    category: str = "All"
    segment: str = "All"


class ChartExplanationRequest(BaseModel):
    chart_name: str = Field(min_length=3, max_length=200)
    chart_data: list = Field(min_length=1, max_length=100)