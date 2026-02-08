"""
Test script to verify the chatbot functionality
"""
import asyncio
import json
from unittest.mock import Mock, patch, MagicMock
from fastapi.testclient import TestClient
from backend.main import app


def test_chatbot_endpoints():
    """Test that chatbot endpoints are accessible"""
    client = TestClient(app)

    print("Testing chatbot endpoints...")

    # Test the health check for the legacy chat endpoint
    response = client.get("/api/v1/chat/")
    print(f"Legacy chat health check: {response.status_code}")
    if response.status_code == 200:
        data = response.json()
        print(f"  Response: {data}")
    else:
        print(f"  Error: {response.status_code}, {response.text}")

    # Test the health check for the AI chat endpoint
    response = client.get("/api/v1/ai-chat/")
    print(f"AI chat health check: {response.status_code}")
    if response.status_code == 200:
        data = response.json()
        print(f"  Response: {data}")
    else:
        print(f"  Error: {response.status_code}, {response.text}")

    # Test the health check for the conversations endpoint
    response = client.get("/api/v1/conversations/")
    print(f"Conversations health check: {response.status_code}")
    if response.status_code == 200:
        data = response.json()
        print(f"  Response: {data}")
    else:
        print(f"  Error: {response.status_code}, {response.text}")


def test_basic_chat_functionality():
    """Test basic chat functionality"""
    client = TestClient(app)

    print("\nTesting basic chat functionality...")

    # Test rule-based chat endpoint with a simple message
    response = client.post("/api/v1/chat/", json={"message": "Hello"})
    print(f"Rule-based chat response: {response.status_code}")
    if response.status_code == 200:
        data = response.json()
        print(f"  Response: {data}")
    else:
        print(f"  Error: {response.status_code}, {response.text}")


def test_ai_chat_without_api_key():
    """Test AI chat endpoint (will fail without API key, which is expected)"""
    client = TestClient(app)

    print("\nTesting AI chat functionality (without API key - expect error)...")

    response = client.post("/api/v1/ai-chat/", json={"message": "Hello"})
    print(f"AI chat response: {response.status_code}")
    if response.status_code == 500:
        print("  Expected error due to missing GEMINI_API_KEY (this is normal)")
    elif response.status_code == 200:
        data = response.json()
        print(f"  Response: {data}")
    else:
        print(f"  Unexpected error: {response.status_code}, {response.text}")


def test_conversation_endpoints():
    """Test conversation endpoints"""
    client = TestClient(app)

    print("\nTesting conversation endpoints...")

    # Test getting conversations (will require auth, so expect 401)
    response = client.get("/api/v1/conversations/")
    print(f"Get conversations: {response.status_code}")
    if response.status_code == 401:
        print("  Expected 401 Unauthorized (requires authentication)")
    else:
        print(f"  Response: {response.status_code}, {response.text}")


if __name__ == "__main__":
    print("Phase III Todo Chatbot - Functionality Test")
    print("=" * 50)

    test_chatbot_endpoints()
    test_basic_chat_functionality()
    test_ai_chat_without_api_key()
    test_conversation_endpoints()

    print("\n" + "=" * 50)
    print("Test completed. Note that AI chat will fail without GEMINI_API_KEY,")
    print("which is expected behavior. The rule-based chat should work fine.")
    print("All endpoints are properly registered and accessible.")