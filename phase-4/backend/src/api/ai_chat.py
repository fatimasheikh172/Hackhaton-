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
    Falls back to rule-based processing if AI services are unavailable.
    """
    try:
        # Create the AI agent instance
        agent = TodoAgent(session=session)

        # Process the user's message
        response = agent.process_command(request.message, current_user_id)

        return AIChatResponse(response=response)
    except Exception as e:
        import traceback
        print(f"Error processing AI chat message: {e}")
        print(f"Error type: {type(e)}")
        traceback.print_exc()
        
        # Import the rule-based processor as fallback
        from app.api.v1.chat.routes import process_todo_command
        
        try:
            # Fallback to rule-based processing
            fallback_response = process_todo_command(request.message, current_user_id, session)
            return AIChatResponse(response=fallback_response)
        except Exception as fallback_error:
            print(f"Fallback processing also failed: {fallback_error}")
            # Return a helpful error message to the user instead of a 500 error
            return AIChatResponse(
                response="I'm currently experiencing technical difficulties with my AI features. " +
                         "However, I can still help you with basic task management. " +
                         "Please try rephrasing your request or contact support if problems persist."
            )


@router.get("/", response_model=AIChatResponse)
async def ai_chat_health():
    """
    Health check for AI chat endpoint
    """
    return AIChatResponse(response="AI Chat service is running with MCP tools integration.")