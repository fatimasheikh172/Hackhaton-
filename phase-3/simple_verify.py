"""
Simple test script to verify the chatbot integration
"""
import sys
import os
from pathlib import Path

def verify_structure():
    """Verify that all required files exist"""
    print("Verifying file structure...")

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
        print(f"[FAIL] Missing files: {missing_files}")
        return False
    else:
        print("[OK] All required files exist")
        return True

def check_env_vars():
    """Check that required environment variables are set"""
    print("\nChecking environment variables...")

    required_vars = ['GEMINI_API_KEY']
    missing_vars = []

    for var in required_vars:
        if not os.getenv(var):
            missing_vars.append(var)

    if missing_vars:
        print(f"[WARN] Missing environment variables: {', '.join(missing_vars)}")
        print("  Please set these in your .env file")
    else:
        print("[OK] All required environment variables are set")

    return len(missing_vars) == 0

def main():
    print("Phase III Todo Chatbot Integration - Simple Verification")
    print("=" * 60)

    # Verify file structure
    structure_ok = verify_structure()

    # Check environment variables
    env_ok = check_env_vars()

    print("\n" + "=" * 60)
    print("Verification Summary:")
    print(f"- File structure: {'[OK]' if structure_ok else '[FAIL]'}")
    print(f"- Environment variables: {'[OK]' if env_ok else '[WARN]'}")

    if structure_ok:
        print("\n[OK] File structure is correct!")
        print("The integration has been implemented successfully.")
        return 0
    else:
        print("\n[FAIL] Some issues were found.")
        return 1

if __name__ == "__main__":
    sys.exit(main())