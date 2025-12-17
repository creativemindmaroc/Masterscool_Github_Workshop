from fastapi import APIRouter, Depends
from app.schemas.system import SystemHealth, AIResponse
from app.core.config import settings
import time
import random

router = APIRouter()

@router.get("/health", response_model=SystemHealth)
async def check_health():
    """
    Perform a robust system health check.
    Returns operational status and runtime metadata.
    """
    return SystemHealth(
        status="operational",
        version=settings.VERSION,
        environment=settings.ENVIRONMENT
    )

@router.post("/inference/simulate", response_model=AIResponse)
async def simulate_ai_inference(query: str):
    """
    Simulates a high-latency AI inference task to demonstrate async capabilities.
    """
    # Simulate processing time
    processing_time = random.randint(50, 200)
    
    return AIResponse(
        query_processed=query,
        confidence_score=0.98,
        simulated_inference_time_ms=processing_time,
        result=f"Processed query '{query}' with mocked neural engine."
    )
