from pydantic import BaseModel
from typing import Optional
from datetime import datetime

class InterviewSession(BaseModel):
    session_id: str
    created_at: datetime

class Message(BaseModel):
    session_id: str
    role: str  # "user" or "assistant"
    content: str
    timestamp: datetime

class ChatRequest(BaseModel):
    session_id: str
    message: str

class ChatResponse(BaseModel):
    session_id: str
    response: str

class StartInterviewResponse(BaseModel):
    session_id: str
    message: str

class ChatResponse(BaseModel):
    session_id: str
    response: str
    question_number: int
    is_completed: bool
    score: Optional[int] = None
    total_questions: Optional[int] = None
    feedback: Optional[str] = None

class InterviewResultResponse(BaseModel):
    session_id: str
    score: int
    total: int
    percentage: float
    feedback: str
    completed_at: datetime


