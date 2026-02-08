from sqlmodel import Session, select
from typing import List, Optional
from app.models.task import Task
from app.models.user import User
from ..mcp.tool_registry import tool_registry
import uuid
from datetime import datetime, timezone


class TaskService:
    """
    Service layer for task operations that will be exposed as MCP tools
    """

    def __init__(self, session: Session):
        self.session = session

    def create_task(
        self,
        title: str,
        description: Optional[str] = None,
        status: str = "pending",
        priority: str = "medium",
        due_date: Optional[str] = None,
        user_id: str = None
    ) -> dict:
        """
        Create a new task
        """
        # Convert due_date string to datetime if provided
        parsed_due_date = None
        if due_date:
            try:
                parsed_due_date = datetime.fromisoformat(due_date.replace('Z', '+00:00'))
            except ValueError:
                # If parsing fails, try other formats
                try:
                    parsed_due_date = datetime.strptime(due_date, '%Y-%m-%d')
                except ValueError:
                    print(f"Warning: Could not parse due date: {due_date}")

        # Create the task
        db_task = Task(
            title=title,
            description=description or f"Created via chatbot: {title}",
            status=status,
            priority=priority,
            due_date=parsed_due_date,
            user_id=user_id
        )

        self.session.add(db_task)
        self.session.commit()
        self.session.refresh(db_task)

        return {
            "id": str(db_task.id),
            "title": db_task.title,
            "description": db_task.description,
            "status": db_task.status,
            "priority": db_task.priority,
            "due_date": db_task.due_date.isoformat() if db_task.due_date else None,
            "user_id": db_task.user_id,
            "created_at": db_task.created_at.isoformat()
        }

    def get_tasks(self, user_id: str, status: Optional[str] = None, priority: Optional[str] = None) -> List[dict]:
        """
        Get tasks for a user with optional filtering
        """
        # Build query with user_id filter
        query = select(Task).where(Task.user_id == user_id)

        # Apply filters
        if status:
            query = query.where(Task.status == status)
        if priority:
            query = query.where(Task.priority == priority)

        tasks = self.session.exec(query).all()

        # Convert tasks to dictionary format
        result = []
        for task in tasks:
            result.append({
                "id": str(task.id),
                "title": task.title,
                "description": task.description,
                "status": task.status,
                "priority": task.priority,
                "due_date": task.due_date.isoformat() if task.due_date else None,
                "user_id": task.user_id,
                "created_at": task.created_at.isoformat(),
                "updated_at": task.updated_at.isoformat()
            })

        return result

    def update_task(
        self,
        task_id: str,
        title: Optional[str] = None,
        description: Optional[str] = None,
        status: Optional[str] = None,
        priority: Optional[str] = None,
        due_date: Optional[str] = None
    ) -> Optional[dict]:
        """
        Update a task by ID
        """
        # Find the task
        task_uuid = uuid.UUID(task_id)
        task = self.session.get(Task, task_uuid)

        if not task:
            return None

        # Update fields that were provided
        if title is not None:
            task.title = title
        if description is not None:
            task.description = description
        if status is not None:
            task.status = status
        if priority is not None:
            task.priority = priority
        if due_date is not None:
            try:
                parsed_due_date = datetime.fromisoformat(due_date.replace('Z', '+00:00'))
                task.due_date = parsed_due_date
            except ValueError:
                try:
                    parsed_due_date = datetime.strptime(due_date, '%Y-%m-%d')
                    task.due_date = parsed_due_date
                except ValueError:
                    print(f"Warning: Could not parse due date: {due_date}")

        task.updated_at = datetime.now(timezone.utc)
        self.session.add(task)
        self.session.commit()
        self.session.refresh(task)

        return {
            "id": str(task.id),
            "title": task.title,
            "description": task.description,
            "status": task.status,
            "priority": task.priority,
            "due_date": task.due_date.isoformat() if task.due_date else None,
            "user_id": task.user_id,
            "created_at": task.created_at.isoformat(),
            "updated_at": task.updated_at.isoformat()
        }

    def complete_task(self, task_id: str) -> Optional[dict]:
        """
        Mark a task as completed
        """
        task_uuid = uuid.UUID(task_id)
        task = self.session.get(Task, task_uuid)

        if not task:
            return None

        task.status = "completed"
        task.updated_at = datetime.now(timezone.utc)
        self.session.add(task)
        self.session.commit()
        self.session.refresh(task)

        return {
            "id": str(task.id),
            "title": task.title,
            "description": task.description,
            "status": task.status,
            "priority": task.priority,
            "due_date": task.due_date.isoformat() if task.due_date else None,
            "user_id": task.user_id,
            "created_at": task.created_at.isoformat(),
            "updated_at": task.updated_at.isoformat()
        }

    def delete_task(self, task_id: str) -> bool:
        """
        Delete a task by ID
        """
        task_uuid = uuid.UUID(task_id)
        task = self.session.get(Task, task_uuid)

        if not task:
            return False

        self.session.delete(task)
        self.session.commit()
        return True


# Register tools with the tool registry
@tool_registry.register_tool(
    name="create_task",
    description="Create a new task with title, description, status, priority, and due date",
    parameters_schema={
        "type": "object",
        "properties": {
            "title": {"type": "string", "description": "Title of the task"},
            "description": {"type": "string", "description": "Description of the task"},
            "status": {"type": "string", "description": "Status of the task", "default": "pending"},
            "priority": {"type": "string", "description": "Priority of the task", "default": "medium"},
            "due_date": {"type": "string", "description": "Due date of the task in ISO format (YYYY-MM-DD)"},
            "user_id": {"type": "string", "description": "ID of the user who owns the task"}
        },
        "required": ["title", "user_id"]
    }
)
def create_task_wrapper(session: Session, **kwargs):
    service = TaskService(session)
    return service.create_task(**kwargs)


@tool_registry.register_tool(
    name="get_tasks",
    description="Get tasks for a user with optional filtering by status and priority",
    parameters_schema={
        "type": "object",
        "properties": {
            "user_id": {"type": "string", "description": "ID of the user whose tasks to retrieve"},
            "status": {"type": "string", "description": "Filter tasks by status"},
            "priority": {"type": "string", "description": "Filter tasks by priority"}
        },
        "required": ["user_id"]
    }
)
def get_tasks_wrapper(session: Session, **kwargs):
    service = TaskService(session)
    return service.get_tasks(**kwargs)


@tool_registry.register_tool(
    name="update_task",
    description="Update an existing task with new information",
    parameters_schema={
        "type": "object",
        "properties": {
            "task_id": {"type": "string", "description": "ID of the task to update"},
            "title": {"type": "string", "description": "New title for the task"},
            "description": {"type": "string", "description": "New description for the task"},
            "status": {"type": "string", "description": "New status for the task"},
            "priority": {"type": "string", "description": "New priority for the task"},
            "due_date": {"type": "string", "description": "New due date for the task in ISO format (YYYY-MM-DD)"}
        },
        "required": ["task_id"]
    }
)
def update_task_wrapper(session: Session, **kwargs):
    service = TaskService(session)
    return service.update_task(**kwargs)


@tool_registry.register_tool(
    name="complete_task",
    description="Mark a task as completed",
    parameters_schema={
        "type": "object",
        "properties": {
            "task_id": {"type": "string", "description": "ID of the task to mark as completed"}
        },
        "required": ["task_id"]
    }
)
def complete_task_wrapper(session: Session, **kwargs):
    service = TaskService(session)
    return service.complete_task(**kwargs)


@tool_registry.register_tool(
    name="delete_task",
    description="Delete a task by ID",
    parameters_schema={
        "type": "object",
        "properties": {
            "task_id": {"type": "string", "description": "ID of the task to delete"}
        },
        "required": ["task_id"]
    }
)
def delete_task_wrapper(session: Session, **kwargs):
    service = TaskService(session)
    return service.delete_task(**kwargs)