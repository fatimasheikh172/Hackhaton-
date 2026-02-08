from typing import Dict, Callable, Any, List
import inspect
from pydantic import BaseModel


class ToolRegistry:
    """
    Registry for MCP tools that can be called by the AI agent
    """

    def __init__(self):
        self.tools: Dict[str, Dict[str, Any]] = {}

    def register_tool(self, name: str, description: str, parameters_schema: dict):
        """
        Decorator to register a tool with its schema
        """
        def decorator(func: Callable):
            self.tools[name] = {
                "function": func,
                "description": description,
                "parameters": parameters_schema,
                "name": name
            }
            return func
        return decorator

    def get_tool_spec(self, name: str) -> Dict[str, Any]:
        """
        Get the specification for a registered tool
        """
        if name not in self.tools:
            raise ValueError(f"Tool '{name}' not found in registry")
        return self.tools[name]["parameters"]

    def get_tool_function(self, name: str) -> Callable:
        """
        Get the function for a registered tool
        """
        if name not in self.tools:
            raise ValueError(f"Tool '{name}' not found in registry")
        return self.tools[name]["function"]

    def get_all_tools_specs(self) -> List[Dict[str, Any]]:
        """
        Get specifications for all registered tools
        """
        tools_specs = []
        for name, tool_info in self.tools.items():
            tools_specs.append({
                "type": "function",
                "function": {
                    "name": name,
                    "description": tool_info["description"],
                    "parameters": tool_info["parameters"]
                }
            })
        return tools_specs

    def call_tool(self, name: str, **kwargs) -> Any:
        """
        Call a registered tool with the provided arguments
        """
        if name not in self.tools:
            raise ValueError(f"Tool '{name}' not found in registry")

        tool_func = self.tools[name]["function"]

        # Validate arguments match the expected signature
        sig = inspect.signature(tool_func)
        bound_args = sig.bind(**kwargs)
        bound_args.apply_defaults()

        return tool_func(**bound_args.arguments)


# Global instance of the tool registry
tool_registry = ToolRegistry()