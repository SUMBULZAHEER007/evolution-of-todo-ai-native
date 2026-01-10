from fastapi import APIRouter, Depends, HTTPException
from pydantic import BaseModel
from typing import Optional, List
from sqlmodel import Session
from app.database.session import get_session
from app.services.ai_agent import process_user_message


router = APIRouter()


class ChatRequest(BaseModel):
    message: str
    session_id: Optional[str] = "default"


class ChatResponse(BaseModel):
    response: str
    session_id: str
    language: Optional[str] = None


@router.post("/chat/", response_model=ChatResponse)
async def chat_with_ai(request: ChatRequest) -> ChatResponse:
    """
    Process a user message through the AI agent and return the response.
    """
    try:
        # Process the message through the AI agent
        response = process_user_message(request.message, request.session_id)
        
        # For now, we're not extracting the language from the response
        # In a more sophisticated implementation, we would track language per session
        return ChatResponse(
            response=response,
            session_id=request.session_id
        )
    except Exception as e:
        raise HTTPException(status_code=500, detail=f"Error processing chat message: {str(e)}")


@router.post("/chat/start/")
async def start_chat_session() -> dict:
    """
    Initialize a new chat session.
    """
    import uuid
    session_id = str(uuid.uuid4())
    return {"session_id": session_id}