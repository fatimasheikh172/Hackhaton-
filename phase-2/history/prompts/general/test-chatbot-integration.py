import subprocess
import sys
import os
import signal
import time

def test_chatbot():
    """Test script to verify chatbot functionality"""
    print("Testing chatbot functionality...")

    # Test the backend chat endpoint
    try:
        import requests

        # Assuming the backend is running on localhost:8000
        response = requests.post("http://localhost:8000/api/v1/chat",
                                json={"message": "Hello, can you help me create a task?"})

        if response.status_code == 200:
            data = response.json()
            print(f"✅ Chatbot response: {data['response']}")
            print("✅ Chatbot functionality is working!")
        else:
            print(f"❌ Chatbot endpoint returned status code: {response.status_code}")

    except ImportError:
        print("requests library not available, skipping test")
    except Exception as e:
        print(f"❌ Error testing chatbot: {e}")

if __name__ == "__main__":
    test_chatbot()