from sqlmodel import SQLModel, Field
from typing import Optional
from datetime import datetime
import uuid
from datetime import timezone


class MessageBase(SQLModel):
    conversation_id: uuid.UUID = Field(foreign_key="conversations.id", nullable=False)
    role: str = Field(max_length=20, nullable=False)  # 'user', 'assistant', 'system'
    content: str = Field(nullable=False)


class Message(MessageBase, table=True):
    __tablename__ = "messages"

    id: uuid.UUID = Field(default_factory=uuid.uuid4, primary_key=True)
    created_at: datetime = Field(default_factory=lambda: datetime.now(timezone.utc))


class MessageCreate(MessageBase):
    pass


class MessageUpdate(SQLModel):
    content: Optional[str] = None