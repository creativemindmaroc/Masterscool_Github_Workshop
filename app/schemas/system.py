from pydantic import BaseModel, Field
from datetime import datetime
from typing import Optional

class SystemHealth(BaseModel):
    status: str = Field(..., description="Current operational status of the system")
    version: str = Field(..., description="Deployed version semantic string")
    environment: str = Field(..., description="Runtime environment")
    timestamp: datetime = Field(default_factory=datetime.utcnow)

class AIResponse(BaseModel):
    query_processed: str
    confidence_score: float
    simulated_inference_time_ms: int
    result: str
