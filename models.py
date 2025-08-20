from typing import Optional, List, Dict, Any
from pydantic import BaseModel

class ChatRequest(BaseModel):
    url: str
    prompt: Optional[str] = None
    session_id: Optional[str] = "default"

class ChatResponse(BaseModel):
    text: str
    results: List[Dict[str, Any]]
    session_id: str
