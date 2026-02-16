from typing import List, Dict, Any
from typing import List, Dict, Any
from ..core.gemini_adapter import get_gemini_adapter
from ..mcp.tool_registry import tool_registry
from sqlmodel import Session
from ..mcp.tool_registry import tool_registry
from sqlmodel import Session


class TodoAgent:
    """
    AI Agent for handling todo-related commands using Gemini and MCP tools
    """

    def __init__(self, session: Session):
        self.session = session
        self.gemini_adapter = get_gemini_adapter()
        self.tool_registry = tool_registry

    def process_command(self, user_input: str, user_id: str) -> str:
        """
        Process a natural language command and return a response
        """
        # Prepare the system message to guide the AI
        system_message = {
            "role": "system",
            "content": f"""You are a helpful todo assistant. You can help users create, read, update, and delete tasks.
            You have access to the following tools:
            - create_task: Create a new task
            - get_tasks: Get tasks for the user
            - update_task: Update an existing task
            - complete_task: Mark a task as completed
            - delete_task: Delete a task

            Always use the appropriate tool when the user wants to perform one of these actions.
            When creating tasks, if the user_id is needed but not provided, use the user_id from the context: {user_id}.
            When getting tasks, use the user_id from the context: {user_id} to filter tasks for this specific user.
            If the user asks for general help or just chats, respond normally without using tools.
            When creating tasks, make sure to extract a clear and concise task title from the user's request.
            """
        }

        # Prepare the user message
        user_message = {
            "role": "user",
            "content": user_input
        }

        # Get available tools
        tools = self.tool_registry.get_all_tools_specs()

        # Call the Gemini API with tools
        response = self.gemini_adapter.chat_completion(
            messages=[system_message, user_message],
            tools=tools,
            temperature=0.7
        )

        # Extract tool calls from the response
        tool_calls = self.gemini_adapter.extract_tool_calls(response)

        if tool_calls:
            # Process tool calls
            tool_results = []

            for tool_call in tool_calls:
                tool_name = tool_call["function"]["name"]
                arguments = eval(tool_call["function"]["arguments"])  # Note: In production, use json.loads safely

                # Ensure user_id is included where needed
                if tool_name in ["create_task", "get_tasks"] and "user_id" not in arguments:
                    arguments["user_id"] = user_id
                elif tool_name in ["update_task", "complete_task", "delete_task"] and "user_id" not in arguments:
                    # These functions may not need user_id but the underlying data access does
                    pass

                try:
                    # Call the tool with the session
                    result = self.tool_registry.call_tool(tool_name, session=self.session, **arguments)

                    tool_results.append({
                        "tool_call_id": tool_call["id"],
                        "result": result
                    })
                except Exception as e:
                    tool_results.append({
                        "tool_call_id": tool_call["id"],
                        "result": f"Error calling tool {tool_name}: {str(e)}"
                    })

            # Prepare tool results for follow-up
            tool_messages = []
            for tool_result in tool_results:
                tool_messages.append({
                    "role": "tool",
                    "content": str(tool_result["result"]),
                    "tool_call_id": tool_result["tool_call_id"]
                })

            # Get final response considering tool results
            final_messages = [system_message, user_message] + tool_messages
            final_response = self.gemini_adapter.chat_completion(
                messages=final_messages,
                temperature=0.3
            )

            return self.gemini_adapter.extract_response_content(final_response)
        else:
            # If no tools were called, return the original response content
            return self.gemini_adapter.extract_response_content(response)