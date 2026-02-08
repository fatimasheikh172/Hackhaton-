from fastapi import APIRouter, Depends, HTTPException
from pydantic import BaseModel
from sqlmodel import Session
from app.database.database import get_session
from app.auth.dependencies import get_current_user_id
from ..agents.todo_agent import TodoAgent


router = APIRouter(prefix="/ai-chat", tags=["ai-chat"])


class AIChatRequest(BaseModel):
    message: str


class AIChatResponse(BaseModel):
    response: str


@router.post("/", response_model=AIChatResponse)
async def ai_chat_endpoint(
    request: AIChatRequest,
    current_user_id: str = Depends(get_current_user_id),
    session: Session = Depends(get_session)
):
    """
    AI-powered chat endpoint that uses MCP tools to interact with todo functionality
    """
    try:
        # Create the AI agent instance
        agent = TodoAgent(session=session)

        # Process the user's message
        response = agent.process_command(request.message, current_user_id)

        return AIChatResponse(response=response)
    except Exception as e:
        print(f"Error processing AI chat message: {e}")
        raise HTTPException(status_code=500, detail="Error processing AI chat message")


@router.get("/", response_model=AIChatResponse)
async def ai_chat_health():
    """
    Health check for AI chat endpoint
    """
    return AIChatResponse(response="AI Chat service is running with MCP tools integration.")