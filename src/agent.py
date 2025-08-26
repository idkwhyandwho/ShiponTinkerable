from google.adk.tools.base_tool import BaseTool

class GreeterTool(BaseTool):
    def __init__(self, name: str, greeting_message: str):
        super().__init__(
            name="greeter",
            description="A tool that provides a greeting."
        )
        self.tool_name = name  # To avoid conflict with BaseTool's name
        self.greeting_message = greeting_message

    def greet(self) -> str:
        """Returns a greeting message."""
        return f"[{self.tool_name}] {self.greeting_message}"
