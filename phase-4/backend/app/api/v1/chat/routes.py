from fastapi import APIRouter, HTTPException, Depends
from pydantic import BaseModel
from typing import List, Dict, Any
import re
from datetime import datetime
from sqlmodel import Session, select
from app.models.user import User
from app.models.task import Task
from app.schemas.task import TaskCreate
from app.database.database import get_session
from app.auth.dependencies import get_current_user_id

router = APIRouter(prefix="/chat", tags=["chat"])

class ChatRequest(BaseModel):
    message: str

class ChatResponse(BaseModel):
    response: str

# Dictionary of Roman Urdu keywords mapped to English equivalents
ROMAN_URDU_KEYWORDS = {
    # Task creation keywords
    "bnana": "create",
    "banaya": "create",
    "create": "create",
    "add": "create",
    "new": "create",
    "karna": "create",
    "kar": "create",
    "task": "task",
    "kaam": "task",
    "work": "task",
    "todo": "task",

    # Completion keywords
    "complete": "complete",
    "done": "complete",
    "finish": "complete",
    "ho gya": "complete",
    "hogya": "complete",
    "khatam": "complete",
    "mukammal": "complete",

    # Update keywords
    "update": "update",
    "change": "update",
    "badlo": "update",
    "tadil": "update",
    "modify": "update",

    # List keywords
    "list": "list",
    "show": "list",
    "dekhna": "list",
    "dekho": "list",
    "dikhao": "list",
    "sab": "list",
    "all": "list",

    # Deletion keywords
    "delete": "delete",
    "remove": "delete",
    "hatana": "delete",
    "hatao": "delete",
    "cancel": "delete",

    # Greetings
    "hello": "hello",
    "hi": "hello",
    "hey": "hello",
    "assalam": "hello",
    "salam": "hello",
    "aoa": "hello",

    # Help
    "help": "help",
    "madad": "help",
}

def detect_language_and_extract_keywords(message: str) -> tuple:
    """
    Detect if message contains Roman Urdu or English keywords and extract relevant information
    """
    message_lower = message.lower().strip()
    processed_message = message_lower

    # Replace Roman Urdu keywords with English equivalents
    for urdu_word, eng_word in ROMAN_URDU_KEYWORDS.items():
        processed_message = processed_message.replace(urdu_word, eng_word)

    # Normalize multiple spaces
    import re
    processed_message = re.sub(r'\s+', ' ', processed_message).strip()

    return processed_message, message_lower

# Simple rule-based chatbot logic
def process_todo_command(message: str, user_id: str, session: Session) -> str:
    """
    Process natural language commands related to todo management in both English and Roman Urdu
    """
    # Import datetime functions needed for due date parsing
    from datetime import datetime, timedelta, timezone
    # Import Task model here to ensure it's properly available in function scope
    from app.models.task import Task as TaskModel
    processed_msg, original_msg = detect_language_and_extract_keywords(message)
    message_lower = processed_msg

    # Extract task information from natural language
    if "create" in message_lower or "add" in message_lower or "new" in message_lower:
        # Try to extract task description - enhanced to work with both languages
        # Look for patterns like "create task to [description]", "bnana kaam [description]", etc.
        task_patterns = [
            r'(?:create|add|make|new|bnana|banaya|karna|kar)\s+(?:a\s+)?(?:task|kaam|work|todo|to-do|item)\s+(?:called|named|to|for)?\s*(.+?)(?:\s+due|\s+by|\s+on|\s+at|$)',
            r'(?:create|add|make|new|bnana|banaya|karna|kar)\s+(?:a\s+)?(.+?)(?:\s+due|\s+by|\s+on|\s+at|$)',
            r'(?:kaam|task|work)\s+(?:bnana|karna|kar)\s+(.+?)(?:\s+due|\s+by|\s+on|\s+at|$)',
            r'(?:create|add|make|new|bnana|banaya|karna|kar)\s+(.+?)(?:\s+due|\s+by|\s+on|\s+at|$)',
            r'(?:create|add|make|new|bnana|banaya|karna|kar)\s+(?:a\s+)?(?:task|kaam|work|todo|to-do|item)\s+(.+?)(?:\s+due|\s+by|\s+on|\s+at|$)'
        ]

        task_title = None
        for pattern in task_patterns:
            task_match = re.search(pattern, message_lower, re.IGNORECASE)
            if task_match:
                task_title = task_match.group(1).strip()
                break

        # If no task title found with patterns, try to extract it differently
        if not task_title or task_title == "":
            # Look for anything after common task creation words
            words_after_creation = re.split(r'(?:create|add|make|bnana|banaya|karna|kar)\s+', message_lower, flags=re.IGNORECASE)
            if len(words_after_creation) > 1:
                # Take the last part after the creation word
                potential_task = words_after_creation[-1].strip()
                # Remove common words that might not be part of the task
                potential_task = re.sub(r'^(a\s+|the\s+|an\s+)', '', potential_task)
                if potential_task and len(potential_task) > 0:
                    task_title = potential_task

        # If still no title, try to extract from the original message
        if not task_title or task_title == "":
            # Look for content after "create task" or "kaam bnana" in original message
            original_lower = original_msg.lower()
            for phrase in ["create task", "add task", "make task", "bnana kaam", "karna kaam", "kaam bnana"]:
                if phrase in original_lower:
                    idx = original_lower.find(phrase)
                    if idx != -1:
                        potential_task = original_lower[idx + len(phrase):].strip()
                        if potential_task:
                            task_title = potential_task
                            break

        if task_title and task_title != "":
            # Clean up the extracted task title
            task_title = task_title.strip().replace("to", "").replace("for", "").strip()

            # Check for due date patterns in the original message
            due_match = re.search(r'due\s+(?:in|on|by)\s+([^,.]+)|(kal|aaj|today|tomorrow)', original_msg, re.IGNORECASE)
            due_date = None
            if due_match:
                due_str = due_match.group(1) or due_match.group(2)
                if due_str:
                    due_str = due_str.strip()
                    # Try to parse the due date - this is a simplified approach
                    # In a real app, you'd want more sophisticated date parsing
                    if "today" in due_str.lower() or "aaj" in due_str.lower():
                        from datetime import datetime, timedelta
                        due_date = datetime.now() + timedelta(days=1)  # Tomorrow for today
                    elif "tomorrow" in due_str.lower() or "kal" in due_str.lower():
                        from datetime import datetime, timedelta
                        due_date = datetime.now() + timedelta(days=1)

            # Create the task in the database
            try:
                # Validate required fields before creating task
                if not task_title or not user_id:
                    return f"Cannot create task: Missing required information. Title: '{task_title}', User ID: '{user_id}'"

                # Validate user_id is a proper UUID
                try:
                    import uuid
                    uuid.UUID(user_id)
                except ValueError:
                    return f"Invalid user ID format: '{user_id}'. Please log in again."

                # Use the TaskModel imported at the beginning of the function
                db_task = TaskModel(
                    title=task_title,
                    description=f"Created via chatbot: {message}",
                    due_date=due_date,
                    status="pending",
                    priority="medium",
                    user_id=user_id
                )

                session.add(db_task)
                session.commit()
                session.refresh(db_task)

                # Verify the task was created successfully
                if db_task.id:
                    return f"Task '{task_title}' has been created successfully!"
                else:
                    return f"Task '{task_title}' was not created properly. Please try again."

            except Exception as db_error:
                session.rollback()
                print(f"Database error creating task: {str(db_error)}")
                print(f"Task details - Title: '{task_title}', User ID: '{user_id}', Due date: {due_date}")
                print(f"Error type: {type(db_error)}")
                import traceback
                traceback.print_exc()
                return f"Sorry, I encountered an error creating the task '{task_title}'. Please try again."

        # Check for due date patterns without specific task
        due_match = re.search(r'due\s+(?:in|on|by)\s+([^,.]+)|(?:kal|aaj|today|tomorrow)', message_lower, re.IGNORECASE)
        if due_match:
            due_date = (due_match.group(1) or due_match.group(2)).strip()
            return f"I've noted that you want to create a task due {due_date}. Please specify what task you'd like to create."

        return "Sure, I can help you create a task. Could you please specify what task you'd like to create?"

    elif "complete" in message_lower or "done" in message_lower or "finish" in message_lower or "ho gya" in message_lower or "hogya" in message_lower or "khatam" in message_lower or "mukammal" in message_lower:
        # Extract task to mark as complete
        task_patterns = [
            r'(?:mark|set|complete|finish|done|ho gya|hogya|khatam|mukammal)\s+(?:as\s+)?(?:done|completed|finished|ho gya|hogya|khatam|mukammal)\s*(.+?)(?:\s+as|\.|$)',
            r'(?:mark|set|complete|finish|done|ho gya|hogya|khatam|mukammal)\s+(.+?)(?:\s+as|\.|$)',
            r'(?:kaam|task)\s+(?:complete|done|ho gya|hogya|khatam|mukammal)\s+(.+?)(?:\s+as|\.|$)'
        ]

        task_desc = None
        for pattern in task_patterns:
            task_match = re.search(pattern, message_lower)
            if task_match:
                task_desc = task_match.group(1).strip()
                break

        if task_desc and task_desc != "":
            try:
                # Find and update the task in the database
                from datetime import datetime, timezone
                from sqlmodel import select

                # Find the task by title for the current user
                stmt = select(TaskModel).where(
                    TaskModel.user_id == user_id,
                    TaskModel.title.ilike(f'%{task_desc}%')  # Using ilike for case-insensitive partial match
                ).order_by(TaskModel.created_at.desc())  # Get the most recent one if multiple match

                task = session.exec(stmt).first()

                if task:
                    task.status = "completed"
                    task.updated_at = datetime.now(timezone.utc)
                    session.add(task)
                    session.commit()

                    return f"Task '{task.title}' has been marked as complete!"
                else:
                    return f"I couldn't find a task containing '{task_desc}'. Would you like me to list your tasks?"
            except Exception as db_error:
                session.rollback()
                print(f"Database error marking task as complete: {db_error}")
                return f"Sorry, I encountered an error marking the task as complete. Please try again."

        return "Sure, I can help you mark a task as complete. Could you please specify which task?"

    elif "update" in message_lower or "change" in message_lower or "modify" in message_lower or "badlo" in message_lower or "tadil" in message_lower:
        # Extract task to update
        task_patterns = [
            r'(?:update|change|modify|badlo|tadil)\s+(.+?)(?:\s+to|:\s+)',
            r'(?:kaam|task)\s+(?:update|change|modify|badlo|tadil)\s+(.+?)(?:\s+to|:\s+)'
        ]

        task_desc = None
        for pattern in task_patterns:
            task_match = re.search(pattern, message_lower)
            if task_match:
                task_desc = task_match.group(1).strip()
                break

        if task_desc and task_desc != "":
            return f"I've noted that you want to update '{task_desc}'. In a real implementation, this would connect to your task update API."

        return "Sure, I can help you update a task. Could you please specify which task and what you'd like to change?"

    elif "list" in message_lower or "show" in message_lower or "all" in message_lower or "dekhna" in message_lower or "dekho" in message_lower or "dikhao" in message_lower or "sab" in message_lower:
        try:
            from sqlmodel import select

            # Build query for user's tasks
            query = select(TaskModel).where(TaskModel.user_id == user_id)

            # Apply filters based on message
            if "completed" in message_lower or "ho gya" in message_lower or "hogya" in message_lower or "khatam" in message_lower or "mukammal" in message_lower:
                query = query.where(TaskModel.status == "completed")
            elif "pending" in message_lower or "incomplete" in message_lower:
                query = query.where(TaskModel.status == "pending")

            # Get tasks from database
            tasks = session.exec(query).all()

            if not tasks:
                if "completed" in message_lower or "ho gya" in message_lower or "hogya" in message_lower or "khatam" in message_lower or "mukammal" in message_lower:
                    return "You don't have any completed tasks."
                elif "pending" in message_lower or "incomplete" in message_lower:
                    return "You don't have any pending tasks."
                else:
                    return "You don't have any tasks yet. Try creating one!"

            # Format the task list response
            task_list = []
            for task in tasks[:10]:  # Limit to first 10 tasks to avoid too much output
                status_icon = "✅" if task.status == "completed" else "⏳"
                task_list.append(f"{status_icon} {task.title}")

            if len(tasks) > 10:
                task_list.append(f"... and {len(tasks) - 10} more tasks")

            task_summary = "\n".join(task_list)

            if "completed" in message_lower or "ho gya" in message_lower or "hogya" in message_lower or "khatam" in message_lower or "mukammal" in message_lower:
                return f"Here are your completed tasks:\n{task_summary}"
            elif "pending" in message_lower or "incomplete" in message_lower:
                return f"Here are your pending tasks:\n{task_summary}"
            else:
                return f"Here are your tasks:\n{task_summary}"
        except Exception as db_error:
            print(f"Database error listing tasks: {db_error}")
            return "Sorry, I encountered an error retrieving your tasks. Please try again."

    elif "delete" in message_lower or "remove" in message_lower or "cancel" in message_lower or "hatana" in message_lower or "hatao" in message_lower:
        # Extract task to delete
        task_patterns = [
            r'(?:delete|remove|cancel|hatana|hatao)\s+(.+?)(?:\s+from|\.|$)',
            r'(?:kaam|task)\s+(?:delete|remove|cancel|hatana|hatao)\s+(.+?)(?:\s+from|\.|$)'
        ]

        task_desc = None
        for pattern in task_patterns:
            task_match = re.search(pattern, message_lower)
            if task_match:
                task_desc = task_match.group(1).strip()
                break

        if task_desc and task_desc != "":
            try:
                # Find and delete the task from the database
                from sqlmodel import select

                # Find the task by title for the current user
                stmt = select(TaskModel).where(
                    TaskModel.user_id == user_id,
                    TaskModel.title.ilike(f'%{task_desc}%')  # Using ilike for case-insensitive partial match
                ).order_by(TaskModel.created_at.desc())  # Get the most recent one if multiple match

                task = session.exec(stmt).first()

                if task:
                    session.delete(task)
                    session.commit()

                    return f"Task '{task.title}' has been deleted!"
                else:
                    return f"I couldn't find a task containing '{task_desc}'. Would you like me to list your tasks?"
            except Exception as db_error:
                session.rollback()
                print(f"Database error deleting task: {db_error}")
                return f"Sorry, I encountered an error deleting the task. Please try again."

        return "Sure, I can help you delete a task. Could you please specify which task?"

    elif "hello" in message_lower or "hi" in message_lower or "hey" in message_lower or "assalam" in message_lower or "salam" in message_lower or "aoa" in message_lower:
        return "Hello! I'm your Todo Assistant. I can help you create, update, complete, or list your tasks. Try saying 'Create a task to buy groceries' or 'Kaam bnana groceries khareedne'."

    elif "help" in message_lower or "madad" in message_lower:
        return "I'm your Todo Assistant! You can ask me to:\n- Create tasks: 'Create a task to buy groceries' or 'Kaam bnana groceries khareedne'\n- List tasks: 'Show my tasks' or 'Meray kaam dikhao'\n- Complete tasks: 'Mark grocery shopping as done' or 'Grocery shopping complete kar'\n- Update tasks: 'Change the due date of project meeting to Friday'\n- Delete tasks: 'Delete the old assignment task' or 'Purana assignment hatado'"

    else:
        # Try to extract any task-like phrases in both languages
        task_keywords = ["task", "kaam", "work", "todo", "to-do", "do ", "buy ", "call ", "schedule ", "meeting", "appointment", "bnana", "karna", "kar"]
        for keyword in task_keywords:
            if keyword in message_lower:
                # Extract potential task description
                parts = message.split(keyword, 1)
                if len(parts) > 1:
                    task_desc = parts[1].strip()
                    if task_desc:
                        return f"It sounds like you want to do something with '{task_desc}'. Could you clarify if you want to create, update, complete, or delete this task?"

        return f"I understand you said: '{message}'. I'm your Todo Assistant and can help with managing your tasks in both English and Roman Urdu. Try asking me to create, list, update, or complete a task."

@router.post("/", response_model=ChatResponse)
async def chat_endpoint(
    request: ChatRequest,
    current_user_id: str = Depends(get_current_user_id),
    session: Session = Depends(get_session)
):
    """
    Chat endpoint that processes natural language commands related to todo management
    """
    try:
        response_text = process_todo_command(request.message, current_user_id, session)
        return ChatResponse(response=response_text)
    except Exception as e:
        print(f"Error processing chat message: {e}")
        raise HTTPException(status_code=500, detail="Error processing chat message")

@router.get("/", response_model=ChatResponse)
async def chat_health():
    """
    Health check for chat endpoint
    """
    return ChatResponse(response="Chat service is running. Support available in English and Roman Urdu.")