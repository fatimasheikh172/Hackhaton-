from contextlib import asynccontextmanager
from fastapi import FastAPI, Request
from fastapi.middleware.cors import CORSMiddleware
from fastapi.responses import JSONResponse
import logging
from datetime import datetime

# Routers
from app.api.v1.tasks.routes import router as tasks_router
from app.api.v1.auth.routes import router as auth_router
from app.api.v1.chat.routes import router as chat_router
from src.api.ai_chat import router as ai_chat_router
from src.api.conversations import router as conversations_router

from app.database.database import create_db_and_tables

# -------------------------------------------------
# Logging
# -------------------------------------------------
logging.basicConfig(level=logging.INFO)
logger = logging.getLogger("todo-backend")

# -------------------------------------------------
# Lifespan
# -------------------------------------------------
@asynccontextmanager
async def lifespan(app: FastAPI):
    logger.info("🚀 Backend starting...")
    try:
        create_db_and_tables()
        logger.info("✅ Database ready")
        yield
    except Exception as e:
        logger.error(f"❌ Startup failed: {e}")
        raise
    finally:
        logger.info("🛑 Backend shutting down")

# -------------------------------------------------
# App
# -------------------------------------------------
app = FastAPI(
    title="Todo API",
    version="1.0.0",
    lifespan=lifespan
)

# -------------------------------------------------
# CORS (SAFE + K8s FRIENDLY)
# -------------------------------------------------
app.add_middleware(
    CORSMiddleware,
    allow_origins=[
        "http://localhost:3000",
        "http://localhost:3001",
        "http://localhost:3002",
        "https://hackhaton-ii-five.vercel.app",
    ],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

# -------------------------------------------------
# Health checks (VERY IMPORTANT)
# -------------------------------------------------
@app.get("/health", tags=["Health"])
def health():
    return {
        "status": "ok",
        "service": "todo-backend",
        "time": datetime.utcnow().isoformat()
    }

@app.get("/api/v1/health", tags=["Health"])
def api_health():
    return {
        "status": "ok",
        "api": "v1",
        "time": datetime.utcnow().isoformat()
    }

# -------------------------------------------------
# Root
# -------------------------------------------------
@app.get("/")
def root():
    return {"message": "Todo API running"}

# -------------------------------------------------
# Routers
# -------------------------------------------------
app.include_router(tasks_router, prefix="/api/v1")
app.include_router(auth_router, prefix="/api/v1")
app.include_router(chat_router, prefix="/api/v1")
app.include_router(ai_chat_router, prefix="/api/v1")
app.include_router(conversations_router, prefix="/api/v1")

# -------------------------------------------------
# Error handlers
# -------------------------------------------------
@app.exception_handler(404)
async def not_found(request: Request, exc):
    return JSONResponse(status_code=404, content={"message": "Not Found"})

@app.exception_handler(500)
async def server_error(request: Request, exc):
    logger.error(exc)
    return JSONResponse(status_code=500, content={"message": "Server Error"})
