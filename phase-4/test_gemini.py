"""
Test script to verify Gemini API functionality
"""
import os
import sys
sys.path.insert(0, 'F:/Hackhaton-2/phase-4/backend')

from src.core.gemini_adapter import get_gemini_adapter

def test_gemini_connection():
    print("Testing Gemini API connection...")
    
    try:
        adapter = get_gemini_adapter()
        print("Gemini adapter created successfully")
        
        # Try to make a simple API call
        test_messages = [
            {"role": "user", "content": "Hello, are you working?"}
        ]
        
        response = adapter.chat_completion(
            messages=test_messages
        )
        
        content = adapter.extract_response_content(response)
        print(f"Gemini response: {content}")
        print("✅ Gemini API is working correctly!")
        
    except Exception as e:
        print(f"Error with Gemini API: {e}")
        print("This could be due to:")
        print("1. Invalid GEMINI_API_KEY")
        print("2. Network connectivity issues")
        print("3. Gemini API service unavailability")

if __name__ == "__main__":
    test_gemini_connection()