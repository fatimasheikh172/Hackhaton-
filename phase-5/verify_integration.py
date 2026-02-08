"""
Test script to verify the chatbot integration
"""
import subprocess
import sys
import os
from pathlib import Path

def test_backend_imports():
    """Test that all new modules can be imported without errors"""
    print("Testing backend imports...")

    # Change to backend directory
    backend_dir = Path("backend")
    os.chdir(backend_dir)

    try:
        # Test main imports
        import sys
        sys.path.insert(0, str(Path(".").absolute()))

        # Test the main components
        from src.mcp.tool_registry import tool_registry
        print("✓ Tool registry imported successfully")

        from src.core.gemini_adapter import GeminiAdapter
        print("✓ Gemini adapter imported successfully")

        from src.services.task_service import TaskService
        print("✓ Task service imported successfully")

        from src.agents.todo_agent import TodoAgent
        print("✓ Todo agent imported successfully")

        from src.api.ai_chat import router as ai_chat_router
        print("✓ AI Chat API router imported successfully")

        from src.api.conversations import router as conversations_router
        print("✓ Conversations API router imported successfully")

        # Test that routes can be imported in main app
        from app.api.v1.chat.routes import router as chat_router
        print("✓ Chat API router imported successfully")

        print("\n✓ All imports successful!")
        return True

    except ImportError as e:
        print(f"✗ Import error: {e}")
        return False
    except Exception as e:
        print(f"✗ Unexpected error: {e}")
        return False
    finally:
        # Return to original directory
        os.chdir("..")

def check_env_vars():
    """Check that required environment variables are set"""
    print("\nChecking environment variables...")

    required_vars = ['GEMINI_API_KEY']
    missing_vars = []

    for var in required_vars:
        if not os.getenv(var):
            missing_vars.append(var)

    if missing_vars:
        print(f"⚠ Missing environment variables: {', '.join(missing_vars)}")
        print("  Please set these in your .env file")
    else:
        print("✓ All required environment variables are set")

    return len(missing_vars) == 0

def verify_structure():
    """Verify that all required files exist"""
    print("\nVerifying file structure...")

    required_files = [
        "backend/src/mcp/tool_registry.py",
        "backend/src/core/gemini_adapter.py",
        "backend/src/services/task_service.py",
        "backend/src/agents/todo_agent.py",
        "backend/src/api/ai_chat.py",
        "backend/src/api/conversations.py",
        "backend/src/models/conversation.py",
        "backend/src/models/message.py",
        "backend/app/api/v1/chat/routes.py",
        "frontend/components/ChatWindow.tsx",
        "frontend/lib/api-client.ts"  # Updated with new functions
    ]

    missing_files = []
    for file in required_files:
        if not Path(file).exists():
            missing_files.append(file)

    if missing_files:
        print(f"✗ Missing files: {missing_files}")
        return False
    else:
        print("✓ All required files exist")
        return True

def main():
    print("Phase III Todo Chatbot Integration - Verification Script")
    print("=" * 60)

    # Verify file structure
    structure_ok = verify_structure()

    # Check environment variables
    env_ok = check_env_vars()

    # Test imports
    imports_ok = test_backend_imports()

    print("\n" + "=" * 60)
    print("Verification Summary:")
    print(f"- File structure: {'✓ PASS' if structure_ok else '✗ FAIL'}")
    print(f"- Environment variables: {'✓ PASS' if env_ok else '⚠ PARTIAL'}")
    print(f"- Backend imports: {'✓ PASS' if imports_ok else '✗ FAIL'}")

    if structure_ok and imports_ok:
        print("\n✓ Integration appears to be successful!")
        print("  You can now run the application with the new chatbot features.")
        return 0
    else:
        print("\n✗ Some issues were found. Please review the errors above.")
        return 1

if __name__ == "__main__":
    sys.exit(main())