from openai import OpenAI
import os
from typing import Dict, Any, List
from ..core.config import settings
import json


class GeminiAdapter:
    """
    Adapter class to handle Gemini API calls using OpenAI-compatible interface
    """

    def __init__(self):
        self.api_key = settings.GEMINI_API_KEY
        if not self.api_key:
            # Don't raise an error at initialization, just defer it until usage
            self.client = None
        else:
            self.client = OpenAI(
                api_key=self.api_key,
                base_url="https://generativelanguage.googleapis.com/v1beta/openai/"
            )

    def chat_completion(self, messages: List[Dict[str, str]], tools: List[Dict[str, Any]] = None, **kwargs) -> Any:
        """
        Perform a chat completion using Gemini API
        """
        if not self.api_key or not self.client:
            raise ValueError("GEMINI_API_KEY environment variable is required to use Gemini API")

        try:
            # Prepare the request parameters
            params = {
                "model": kwargs.get("model", "gemini-1.5-flash"),
                "messages": messages
            }

            # Add tools if provided
            if tools:
                params["tools"] = tools

            # Add any additional parameters
            for key, value in kwargs.items():
                if key not in ["messages", "model", "tools"]:
                    params[key] = value

            # Make the API call
            response = self.client.chat.completions.create(**params)
            return response

        except Exception as e:
            print(f"Error in Gemini API call: {e}")
            raise e

    def extract_response_content(self, response) -> str:
        """
        Extract the content from the Gemini API response
        """
        try:
            return response.choices[0].message.content
        except (AttributeError, IndexError, TypeError):
            return "Sorry, I couldn't process your request at the moment."

    def extract_tool_calls(self, response) -> List[Dict[str, Any]]:
        """
        Extract tool calls from the Gemini API response
        """
        try:
            if hasattr(response.choices[0].message, 'tool_calls') and response.choices[0].message.tool_calls:
                tool_calls = []
                for tool_call in response.choices[0].message.tool_calls:
                    tool_calls.append({
                        "id": tool_call.id,
                        "function": {
                            "name": tool_call.function.name,
                            "arguments": tool_call.function.arguments
                        },
                        "type": tool_call.type
                    })
                return tool_calls
            return []
        except (AttributeError, TypeError):
            return []


# Global instance for use throughout the application
def get_gemini_adapter():
    return GeminiAdapter()