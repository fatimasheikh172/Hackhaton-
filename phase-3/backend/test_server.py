"""
Test server to test the chatbot functionality
"""
from fastapi.testclient import TestClient
import sys
import os
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))

from main import app

def test_endpoints():
    client = TestClient(app)

    print("Testing chatbot endpoints...\n")

    # Test health check for legacy chat
    print("1. Testing legacy chat health check:")
    response = client.get("/api/v1/chat/")
    print(f"   Status: {response.status_code}")
    if response.status_code == 200:
        data = response.json()
        print(f"   Response: {data}")
    else:
        print(f"   Error: {response.text}")
    print()

    # Test health check for AI chat
    print("2. Testing AI chat health check:")
    response = client.get("/api/v1/ai-chat/")
    print(f"   Status: {response.status_code}")
    if response.status_code == 200:
        data = response.json()
        print(f"   Response: {data}")
    else:
        print(f"   Error: {response.text}")
    print()

    # Test simple chat message (rule-based)
    print("3. Testing rule-based chat with 'Hello':")
    response = client.post("/api/v1/chat/", json={"message": "Hello"})
    print(f"   Status: {response.status_code}")
    if response.status_code == 200:
        data = response.json()
        print(f"   Response: {data}")
    else:
        print(f"   Error: {response.text}")
    print()

    # Test simple chat message (task creation)
    print("4. Testing rule-based chat with task creation:")
    response = client.post("/api/v1/chat/", json={"message": "Create a task to buy groceries"})
    print(f"   Status: {response.status_code}")
    if response.status_code == 200:
        data = response.json()
        print(f"   Response: {data}")
    else:
        print(f"   Error: {response.text}")
    print()

    # Test conversation endpoints (will fail without auth, which is expected)
    print("5. Testing conversation endpoints (expect 401 without auth):")
    response = client.get("/api/v1/conversations/")
    print(f"   Status: {response.status_code}")
    if response.status_code == 401:
        print("   Expected 401 Unauthorized (requires authentication)")
    else:
        print(f"   Response: {response.text}")
    print()

    print("6. Testing AI chat (will fail without GEMINI_API_KEY):")
    response = client.post("/api/v1/ai-chat/", json={"message": "Hello"})
    print(f"   Status: {response.status_code}")
    if response.status_code == 500:
        print("   Expected error due to missing GEMINI_API_KEY")
    elif response.status_code == 200:
        data = response.json()
        print(f"   Response: {data}")
    else:
        print(f"   Response: {response.text}")
    print()

    print("Test completed!")

if __name__ == "__main__":
    print("Phase III Todo Chatbot - Functional Test")
    print("=" * 50)
    test_endpoints()
    print("=" * 50)
    print("Note: AI Chat will fail without GEMINI_API_KEY (expected behavior)")
    print("Rule-based chat should work fine and respond appropriately")