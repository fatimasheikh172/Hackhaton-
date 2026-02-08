from sqlmodel import SQLModel, Field, create_engine
from typing import Optional
from datetime import datetime
import uuid
from datetime import timezone


class ConversationBase(SQLModel):
    title: str = Field(max_length=255, nullable=False)
    user_id: str = Field(max_length=255, nullable=False)  # Store user_id as string from JWT


class Conversation(ConversationBase, table=True):
    __tablename__ = "conversations"

    id: uuid.UUID = Field(default_factory=uuid.uuid4, primary_key=True)
    created_at: datetime = Field(default_factory=lambda: datetime.now(timezone.utc))
    updated_at: datetime = Field(default_factory=lambda: datetime.now(timezone.utc))


class ConversationCreate(ConversationBase):
    pass


class ConversationUpdate(SQLModel):
    title: Optional[str] = None