# Phase III: Todo Chatbot Integration

## Overview
This document describes the implementation of the AI-powered todo chatbot with OpenAI Agents SDK integration and MCP tools.

## Architecture

### Backend Components

#### 1. MCP Tool Registry (`src/mcp/tool_registry.py`)
- Central registry for AI-accessible tools
- Type-safe tool registration with JSON schemas
- Automatic tool specification generation for AI consumption

#### 2. Gemini Adapter (`src/core/gemini_adapter.py`)
- OpenAI-compatible interface for Google's Gemini API
- Handles chat completions and tool calling
- Manages API key configuration and error handling

#### 3. Task Service (`src/services/task_service.py`)
- Business logic for task operations
- MCP tool wrappers for create, read, update, delete operations
- Proper user isolation and validation

#### 4. AI Agent (`src/agents/todo_agent.py`)
- Natural language processing for todo commands
- Tool orchestration and execution
- Context management and response generation

#### 5. API Endpoints
- `/api/v1/ai-chat` - AI-powered chat with MCP tools
- `/api/v1/chat` - Rule-based chat (fallback/legacy)
- `/api/v1/conversations` - Conversation history management

### Frontend Components

#### 1. Chat Window (`frontend/components/ChatWindow.tsx`)
- Real-time chat interface with message history
- Loading indicators and error handling
- Integration with task creation workflow

#### 2. API Client Extensions
- New functions for AI chat and conversation management
- Error handling and type safety

## Features

### 1. Natural Language Processing
- Create tasks: "Create a task to buy groceries"
- List tasks: "Show my pending tasks"
- Update tasks: "Mark project meeting as complete"
- Multilingual support: English and Roman Urdu

### 2. MCP Tools Integration
- State-of-the-art tool calling architecture
- Type-safe parameter validation
- Automatic schema generation for AI

### 3. Conversation Management
- Persistent conversation history
- User-specific data isolation
- Thread-safe operations

## Technical Specifications

### OpenAI-Compatible Architecture
- Uses official openai Python library with Gemini endpoint
- Same function/tool calling format as OpenAI
- Drop-in replacement capability

### Security & Scalability
- Stateless design for horizontal scaling
- Proper authentication using existing JWT tokens
- User data isolation and validation
- Rate limiting ready

### Integration Points
- Leverages existing auth middleware (`get_current_user_id`)
- Uses existing database session management
- Reuses existing user_id from JWT tokens
- Compatible with existing task models

## Natural Language Commands Supported

### English
- "Create a task to [task description]"
- "Show my tasks" / "Show my pending tasks" / "Show my completed tasks"
- "Mark [task name] as complete"
- "Update [task name] to [new details]"
- "Delete [task name]"

### Roman Urdu
- "Kaam bnana [task description]" / "Kaam karna [task description]"
- "Meray kaam dikhao" / "Meray pending kaam dikhao"
- "[task name] complete kar do"
- "[task name] update kar do"
- "[task name] delete kar do"

## Installation & Setup

1. Install backend dependencies:
```bash
pip install -r backend/requirements.txt
```

2. Set environment variables in `.env`:
```env
GEMINI_API_KEY=your-gemini-api-key-here
```

3. Run the backend:
```bash
cd backend
uvicorn main:app --reload --port 8000
```

4. Run the frontend:
```bash
cd frontend
npm install
npm run dev
```

## API Endpoints

### AI-Powered Chat
- POST `/api/v1/ai-chat` - Send message to AI agent with tool access
- Request: `{ "message": "string" }`
- Response: `{ "response": "string" }`

### Legacy Chat (Rule-based)
- POST `/api/v1/chat` - Send message to rule-based chatbot
- Request: `{ "message": "string" }`
- Response: `{ "response": "string" }`

### Conversation Management
- GET `/api/v1/conversations` - Get user's conversations
- POST `/api/v1/conversations` - Create new conversation
- GET `/api/v1/conversations/{id}` - Get messages in conversation
- DELETE `/api/v1/conversations/{id}` - Delete conversation

All endpoints require authentication via Bearer token.

## Database Schema Changes
Added two new tables:
- `conversations`: Stores conversation metadata (id, title, user_id, timestamps)
- `messages`: Stores individual messages (id, conversation_id, role, content, timestamp)

## Error Handling
- Graceful fallback when AI services are unavailable
- Proper error messages to users
- Server-side logging for debugging
- Validation of all inputs

## Testing
The implementation follows all existing patterns and reuses existing infrastructure, ensuring:
- Zero disruption to existing functionality
- Consistent authentication and authorization
- Proper database transaction handling
- Compatible error response formats