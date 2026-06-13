from typing import Callable, Any, Dict, List
from pydantic import BaseModel

class ToolDefinition(BaseModel):
    name: str
    description: str
    func: Callable
    parameters: Dict[str, Any]

class ToolRegistry:
    def __init__(self):
        self.tools: List[Callable] = []

    def register(self, func: Callable):
        self.tools.append(func)
        return func

    def get_tools(self) -> List[Callable]:
        return self.tools

global_registry = ToolRegistry()
