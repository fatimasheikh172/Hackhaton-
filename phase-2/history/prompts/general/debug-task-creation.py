#!/usr/bin/env python3
"""
Debug script to test task creation logic
"""

def simulate_task_creation():
    """Simulate the task creation logic to identify the issue"""

    # Test data
    task_title = "buy groceries"
    message = "Create a task to buy groceries"
    user_id = "test_user_123"
    due_date = None  # No due date for this example

    print("Testing task creation logic...")
    print(f"Task title: {task_title}")
    print(f"User ID: {user_id}")
    print(f"Due date: {due_date}")

    # Try to simulate what happens when creating a Task object
    try:
        # This simulates what happens in the actual code
        task_data = {
            'title': task_title,
            'description': f"Created via chatbot: {message}",
            'due_date': due_date,
            'status': "pending",
            'priority': "medium",
            'user_id': user_id
        }

        print("Task data prepared:", task_data)
        print("All required fields seem to be present")

        # This would be the actual Task instantiation in real code:
        # db_task = Task(**task_data)
        # session.add(db_task)
        # session.commit()
        # session.refresh(db_task)

        print(">> Task creation logic appears correct")
        print("The issue might be related to:")
        print("  - Database connectivity")
        print("  - Missing database tables")
        print("  - Invalid user_id format")
        print("  - Database constraint violations")

    except Exception as e:
        print(f"ERROR in task creation logic: {e}")
        return False

    return True

if __name__ == "__main__":
    simulate_task_creation()
    print("\nThis test verifies the Python logic but doesn't test actual database operations.")
    print("The real issue may be with database connectivity or schema.")