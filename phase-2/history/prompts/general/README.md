# Todo App with Chatbot

This is a full-stack Todo Management Application with integrated chatbot functionality that allows users to manage their tasks using natural language commands.

## Features

- **User Authentication**: Register, login, and secure access to personal tasks
- **Task Management**: Create, read, update, and delete tasks
- **Chatbot Integration**: Natural language interface to manage tasks
- **Responsive UI**: Works on desktop and mobile devices

## Tech Stack

- **Frontend**: Next.js, TypeScript, Tailwind CSS
- **Backend**: FastAPI, SQLModel, Python
- **Database**: SQLite (for development)
- **Authentication**: JWT-based authentication

## Chatbot Capabilities

The integrated chatbot can understand and respond to various natural language commands:

- **Create Tasks**: "Create a task to buy groceries" or "Add a new task for meeting"
- **List Tasks**: "Show my tasks" or "What are my pending tasks?"
- **Complete Tasks**: "Mark grocery shopping as done" or "Finish the project"
- **Update Tasks**: "Change the due date of project meeting to Friday"
- **Delete Tasks**: "Delete the old assignment task"
- **General Queries**: "Help me" or "What can you do?"

## Setup Instructions

### Backend Setup

1. Navigate to the backend directory:
```bash
cd backend
```

2. Create a virtual environment (optional but recommended):
```bash
python -m venv venv
```

3. Activate the virtual environment:
- On Windows:
```bash
venv\Scripts\activate
```
- On macOS/Linux:
```bash
source venv/bin/activate
```

4. Install dependencies:
```bash
pip install -r requirements.txt
```

5. Start the backend server:
```bash
cd backend
uvicorn main:app --reload
```

The backend will be available at `http://localhost:8000`

### Frontend Setup

1. Navigate to the frontend directory:
```bash
cd frontend
```

2. Install dependencies:
```bash
npm install
```

3. Start the development server:
```bash
npm run dev
```

The frontend will be available at `http://localhost:3000`

## Environment Variables

Create a `.env` file in the backend directory with the following:

```
SECRET_KEY=your-super-secret-key-here
ALGORITHM=HS256
ACCESS_TOKEN_EXPIRE_MINUTES=30
```

## Usage

1. Access the application at `http://localhost:3000`
2. Register a new account or login if you already have one
3. Navigate to the tasks page where you'll see the chatbot panel on the right side
4. Interact with the chatbot to manage your tasks using natural language

## API Endpoints

- `GET /api/v1/` - Health check
- `POST /api/v1/auth/register` - Register a new user
- `POST /api/v1/auth/login` - Login user
- `GET /api/v1/tasks/` - Get user tasks
- `POST /api/v1/tasks/` - Create a new task
- `PUT /api/v1/tasks/{id}` - Update a task
- `DELETE /api/v1/tasks/{id}` - Delete a task
- `POST /api/v1/chat/` - Chat with the todo assistant

## Running Both Servers

For development, you'll need to run both the frontend and backend servers simultaneously. You can use the following approach:

1. Terminal 1 (Backend):
```bash
cd backend
uvicorn main:app --reload
```

2. Terminal 2 (Frontend):
```bash
cd frontend
npm run dev
```

## Troubleshooting

If the chatbot isn't working:

1. Make sure the backend server is running
2. Check that the frontend can reach the backend (CORS settings)
3. Verify that the chat endpoint `/api/v1/chat/` is accessible
4. Check browser console for any JavaScript errors