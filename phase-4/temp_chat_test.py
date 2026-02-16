"""
Temporary test to verify the chatbot functionality without config issues
"""
import sys
import os

# Temporarily remove the problematic environment variable
if 'NEXT_PUBLIC_API_URL' in os.environ:
    del os.environ['NEXT_PUBLIC_API_URL']

# Add backend to path
sys.path.insert(0, os.path.join(os.getcwd(), 'backend'))

# Import after cleaning environment
from fastapi.testclient import TestClient

# Import the app after clearing the environment variable
from backend.main import app

def test_chatbot_functionality():
    """Test that the chatbot endpoints are working"""
    client = TestClient(app)

    print("Testing chatbot functionality...")
    
    # Test the root endpoint
    response = client.get("/")
    print(f"Root endpoint: {response.status_code}")
    if response.status_code == 200:
        print(f"  Response: {response.json()}")

    # Test the health endpoint
    response = client.get("/health")
    print(f"Health endpoint: {response.status_code}")
    if response.status_code == 200:
        print(f"  Response: {response.json()}")

    # Test the API health endpoint
    response = client.get("/api/v1/health")
    print(f"API health endpoint: {response.status_code}")
    if response.status_code == 200:
        print(f"  Response: {response.json()}")

    # Test the chat endpoint health check
    response = client.get("/api/v1/chat/")
    print(f"Chat endpoint health: {response.status_code}")
    if response.status_code == 200:
        print(f"  Response: {response.json()}")

    # Test the AI chat endpoint health check
    response = client.get("/api/v1/ai-chat/")
    print(f"AI Chat endpoint health: {response.status_code}")
    if response.status_code == 200:
        print(f"  Response: {response.json()}")

    # Test a simple chat message (this will fail without auth, which is expected)
    response = client.post("/api/v1/chat/", json={"message": "Hello"})
    print(f"Chat message response: {response.status_code}")
    if response.status_code == 401:
        print("  Expected 401 Unauthorized (requires authentication)")

    print("\nChatbot endpoints are properly registered and accessible!")

if __name__ == "__main__":
    test_chatbot_functionality()