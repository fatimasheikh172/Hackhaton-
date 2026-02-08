from fastapi import APIRouter, Depends, HTTPException
from pydantic import BaseModel
from typing import List, Optional
from sqlmodel import Session, select
from datetime import datetime
from app.database.database import get_session
from app.auth.dependencies import get_current_user_id
from ..models.conversation import Conversation
from ..models.message import Message


router = APIRouter(prefix="/conversations", tags=["conversations"])


class ConversationCreate(BaseModel):
    title: str


class ConversationResponse(BaseModel):
    id: str
    title: str
    user_id: str
    created_at: datetime
    updated_at: datetime


class MessageCreate(BaseModel):
    conversation_id: str
    role: str
    content: str


class MessageResponse(BaseModel):
    id: str
    conversation_id: str
    role: str
    content: str
    created_at: datetime


@router.post("/", response_model=ConversationResponse)
async def create_conversation(
    conversation: ConversationCreate,
    current_user_id: str = Depends(get_current_user_id),
    session: Session = Depends(get_session)
):
    """
    Create a new conversation
    """
    try:
        db_conversation = Conversation(
            title=conversation.title,
            user_id=current_user_id
        )
        session.add(db_conversation)
        session.commit()
        session.refresh(db_conversation)

        return ConversationResponse(
            id=str(db_conversation.id),
            title=db_conversation.title,
            user_id=db_conversation.user_id,
            created_at=db_conversation.created_at,
            updated_at=db_conversation.updated_at
        )
    except Exception as e:
        session.rollback()
        print(f"Error creating conversation: {e}")
        raise HTTPException(status_code=500, detail="Error creating conversation")


@router.get("/", response_model=List[ConversationResponse])
async def get_conversations(
    current_user_id: str = Depends(get_current_user_id),
    session: Session = Depends(get_session)
):
    """
    Get all conversations for the current user
    """
    try:
        conversations = session.exec(
            select(Conversation)
            .where(Conversation.user_id == current_user_id)
            .order_by(Conversation.updated_at.desc())
        ).all()

        return [
            ConversationResponse(
                id=str(conv.id),
                title=conv.title,
                user_id=conv.user_id,
                created_at=conv.created_at,
                updated_at=conv.updated_at
            )
            for conv in conversations
        ]
    except Exception as e:
        print(f"Error getting conversations: {e}")
        raise HTTPException(status_code=500, detail="Error getting conversations")


@router.get("/{conversation_id}", response_model=List[MessageResponse])
async def get_conversation_messages(
    conversation_id: str,
    current_user_id: str = Depends(get_current_user_id),
    session: Session = Depends(get_session)
):
    """
    Get all messages for a specific conversation
    """
    try:
        from uuid import UUID
        conv_uuid = UUID(conversation_id)

        # Verify that the conversation belongs to the user
        conversation = session.get(Conversation, conv_uuid)
        if not conversation or conversation.user_id != current_user_id:
            raise HTTPException(status_code=404, detail="Conversation not found")

        messages = session.exec(
            select(Message)
            .where(Message.conversation_id == conv_uuid)
            .order_by(Message.created_at.asc())
        ).all()

        return [
            MessageResponse(
                id=str(msg.id),
                conversation_id=str(msg.conversation_id),
                role=msg.role,
                content=msg.content,
                created_at=msg.created_at
            )
            for msg in messages
        ]
    except ValueError:
        # Invalid UUID
        raise HTTPException(status_code=400, detail="Invalid conversation ID format")
    except Exception as e:
        print(f"Error getting conversation messages: {e}")
        raise HTTPException(status_code=500, detail="Error getting conversation messages")


@router.delete("/{conversation_id}")
async def delete_conversation(
    conversation_id: str,
    current_user_id: str = Depends(get_current_user_id),
    session: Session = Depends(get_session)
):
    """
    Delete a conversation and its messages
    """
    try:
        from uuid import UUID
        conv_uuid = UUID(conversation_id)

        # Verify that the conversation belongs to the user
        conversation = session.get(Conversation, conv_uuid)
        if not conversation or conversation.user_id != current_user_id:
            raise HTTPException(status_code=404, detail="Conversation not found")

        session.delete(conversation)
        session.commit()

        return {"message": "Conversation deleted successfully"}
    except ValueError:
        # Invalid UUID
        raise HTTPException(status_code=400, detail="Invalid conversation ID format")
    except Exception as e:
        session.rollback()
        print(f"Error deleting conversation: {e}")
        raise HTTPException(status_code=500, detail="Error deleting conversation")