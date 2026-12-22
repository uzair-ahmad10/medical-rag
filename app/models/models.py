from pydantic import BaseModel, Field
from typing import Optional, List


class ChatRequest(BaseModel):
    query: str = Field(..., min_length=3, max_length=2000)
    session_id: Optional[str] = None
    top_k: Optional[int] = None

class Source(BaseModel):
    content: str
    page: Optional[int] = None
    section: Optional[str] = None
    score: Optional[float] = None
    metadata: dict = {}

class ChatResponse(BaseModel):
    answer: str
    sources: List[Source]
    session_id: str
    latency_ms: float
    model: str

class FeedbackRequest(BaseModel):
    session_id: str
    message_id: str
    rating: int = Field(..., ge=1, le=5)
    comment: Optional[str] = None

class HealthResponse(BaseModel):
    status: str
    version: str
    qdrant: str
    redis: str