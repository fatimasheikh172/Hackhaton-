import google.generativeai as genai
from typing import Dict, Any, List
from ..core.config import settings
import json


class GeminiAdapter:
    """
    Adapter class to handle Gemini API calls using Google's native API
    """

    def __init__(self):
        self.api_key = settings.GEMINI_API_KEY
        if not self.api_key:
            self.model = None
        else:
            genai.configure(api_key=self.api_key)
            # Use a model that's known to be available
            self.model = genai.GenerativeModel(
                model_name="gemini-1.5-flash",
                generation_config={
                    "temperature": 0.7,
                    "top_p": 0.95,
                    "top_k": 64,
                    "max_output_tokens": 8192,
                }
            )

    def chat_completion(self, messages: List[Dict[str, str]], tools: List[Dict[str, Any]] = None, **kwargs) -> Any:
        """
        Perform a chat completion using Gemini API
        """
        if not self.api_key or not self.model:
            raise ValueError("GEMINI_API_KEY environment variable is required to use Gemini API")

        try:
            # Convert messages to the format expected by Google's API
            # Google expects alternating 'user' and 'model' roles
            converted_history = []
            for msg in messages:
                role = "user" if msg["role"] in ["user", "system"] else "model"
                converted_history.append({
                    "role": role,
                    "parts": [{"text": msg["content"]}]
                })

            # Create a chat session with history
            chat = self.model.start_chat(history=converted_history[:-1])  # Exclude the last message since we'll send it separately
            
            # Get the last message to send
            last_message = messages[-1]["content"]

            # Handle tools if provided
            if tools:
                # For now, we'll just send the message without tools
                # Google's API has a different tools implementation
                response = chat.send_message(last_message)
            else:
                response = chat.send_message(last_message)

            return response

        except Exception as e:
            print(f"Error in Gemini API call: {e}")
            raise e

    def extract_response_content(self, response) -> str:
        """
        Extract the content from the Gemini API response
        """
        try:
            return response.text
        except AttributeError:
            return "Sorry, I couldn't process your request at the moment."

    def extract_tool_calls(self, response) -> List[Dict[str, Any]]:
        """
        Extract tool calls from the Gemini API response
        """
        # Google's API has a different way of handling function calling
        # For now, return empty list as the implementation would be different
        # This would need to be updated to properly handle Google's function calling
        return []


# Global instance for use throughout the application
def get_gemini_adapter():
    return GeminiAdapter()