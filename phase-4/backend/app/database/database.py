from sqlmodel import create_engine, Session
from typing import Generator
from ..core.config import settings
from ..models.user import User
from ..models.task import Task
from sqlmodel import SQLModel
import logging

# Configure logging
logging.basicConfig(level=logging.INFO)
logger = logging.getLogger(__name__)

# Create database engine
try:
    engine = create_engine(
        settings.DATABASE_URL,
        echo=True,  # Set to False in production
        connect_args={"check_same_thread": False} if "sqlite" in settings.DATABASE_URL else {}
    )
    logger.info(f"Database engine created successfully with URL: {settings.DATABASE_URL}")
except Exception as e:
    logger.error(f"Error creating database engine: {e}")
    raise


def create_db_and_tables():
    """Create database tables for all models"""
    try:
        # Ensure all models are imported before creating tables
        from src.models.conversation import Conversation  # noqa: F401
        from src.models.message import Message  # noqa: F401
        SQLModel.metadata.create_all(engine)
        logger.info("Database tables created successfully")
    except Exception as e:
        logger.error(f"Error creating database tables: {e}")
        raise


def get_session() -> Generator[Session, None, None]:
    with Session(engine) as session:
        yield session