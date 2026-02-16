"""
Test script to register a user and test chat functionality
"""
import requests
import json
import time

BASE_URL = "http://localhost:8000"

def test_chatbot_functionality():
    print("Testing chatbot functionality...")
    
    # Try to register a new user
    print("\n1. Attempting to register a new user...")
    user_email = f"testuser_{int(time.time())}@example.com"
    register_data = {
        "email": user_email,
        "password": "securepassword123",
        "full_name": "Test User"
    }
    
    try:
        register_response = requests.post(
            f"{BASE_URL}/api/v1/auth/register",
            json=register_data
        )
        print(f"Registration response: {register_response.status_code}")
        if register_response.status_code == 200:
            print("Registration successful!")
            user_data = register_response.json()
            print(f"User created: {user_data.get('email', 'Unknown')}")
        else:
            print(f"Registration failed: {register_response.text}")
            # If registration fails due to existing user, try login with a default user
            print("Trying to login with default credentials...")
            
    except Exception as e:
        print(f"Error during registration: {e}")
        return

    # Try to login
    print(f"\n2. Attempting to login with {user_email}...")
    login_data = {
        "email": user_email,
        "password": "securepassword123"
    }
    
    try:
        login_response = requests.post(
            f"{BASE_URL}/api/v1/auth/login",
            json=login_data
        )
        print(f"Login response: {login_response.status_code}")
        
        if login_response.status_code == 200:
            # Extract token from response (the exact format depends on your API)
            login_result = login_response.json()
            print(f"Login successful! Response: {login_result}")
            
            # If the API returns a token directly in the response
            if 'access_token' in login_result:
                token = login_result['access_token']
            else:
                # If we can't get a token, try to get user profile with a placeholder token
                # to see if we can at least call protected endpoints
                print("Token not found in response, trying profile endpoint...")
                
                # Try to get profile with a dummy token to see the expected format
                profile_response = requests.get(
                    f"{BASE_URL}/api/v1/auth/profile",
                    headers={"Authorization": "Bearer dummy-token"}
                )
                print(f"Profile endpoint response: {profile_response.status_code}")
                
                # Now try to test the chat endpoint without proper auth to see the error
                print("\n3. Testing chat endpoint without authentication...")
                chat_response = requests.post(
                    f"{BASE_URL}/api/v1/chat/",
                    json={"message": "Hello"},
                    headers={"Content-Type": "application/json"}
                )
                print(f"Chat endpoint response without auth: {chat_response.status_code}")
                print(f"Response text: {chat_response.text}")
                
                return
        else:
            print(f"Login failed: {login_response.text}")
            return
            
    except Exception as e:
        print(f"Error during login: {e}")
        return

    # Test the chat endpoint with the token
    print("\n3. Testing chat endpoint with authentication...")
    try:
        chat_response = requests.post(
            f"{BASE_URL}/api/v1/chat/",
            json={"message": "Hello"},
            headers={
                "Content-Type": "application/json",
                "Authorization": f"Bearer {token}"
            }
        )
        print(f"Chat endpoint response: {chat_response.status_code}")
        print(f"Response: {chat_response.text}")
    except Exception as e:
        print(f"Error testing chat endpoint: {e}")

    # Test the AI chat endpoint with the token
    print("\n4. Testing AI chat endpoint with authentication...")
    try:
        ai_chat_response = requests.post(
            f"{BASE_URL}/api/v1/ai-chat/",
            json={"message": "Hello"},
            headers={
                "Content-Type": "application/json",
                "Authorization": f"Bearer {token}"
            }
        )
        print(f"AI Chat endpoint response: {ai_chat_response.status_code}")
        print(f"Response: {ai_chat_response.text}")
    except Exception as e:
        print(f"Error testing AI chat endpoint: {e}")

if __name__ == "__main__":
    test_chatbot_functionality()