import pytest
from vector_nexus.config.settings import Settings

def test_settings_load():
    # Mocking environment variables
    import os
    os.environ["GOOGLE_API_KEY"] = "test-key"
    settings = Settings()
    assert settings.GOOGLE_API_KEY == "test-key"
    assert settings.LOG_LEVEL == "INFO"

def test_tool_registry():
    from vector_nexus.tools.base import ToolRegistry
    registry = ToolRegistry()
    
    @registry.register
    def my_tool(x: int):
        return x
    
    assert my_tool in registry.get_tools()
