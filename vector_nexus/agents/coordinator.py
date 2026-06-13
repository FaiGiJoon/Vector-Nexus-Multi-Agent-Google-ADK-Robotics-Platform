from google.adk.agents.llm_agent import Agent
from vector_nexus.config.settings import settings
from vector_nexus.tools.base import global_registry
from vector_nexus.tools.vector_tools import vector_speak, vector_move_forward, vector_get_battery

# Import specialized agents' run functions to enable delegation
# In a real ADK setup, we might use a dedicated orchestration layer
from vector_nexus.agents.home_assistant_agent import home_assistant_agent
from vector_nexus.agents.it_ops_agent import it_ops_agent
from vector_nexus.agents.calendar_agent import calendar_agent
from vector_nexus.agents.security_agent import security_agent
from vector_nexus.agents.vision_agent import vision_agent

async def delegate_to_home_assistant(query: str) -> str:
    """Delegates a smart-home related task to the Home Assistant Agent."""
    result = await home_assistant_agent.run(query)
    return result.text

async def delegate_to_it_ops(query: str) -> str:
    """Delegates an IT operations or ticket-related task to the IT Ops Agent."""
    result = await it_ops_agent.run(query)
    return result.text

async def delegate_to_calendar(query: str) -> str:
    """Delegates a scheduling or calendar-related task to the Calendar Agent."""
    result = await calendar_agent.run(query)
    return result.text

async def delegate_to_security(query: str) -> str:
    """Delegates a security or monitoring task to the Security Agent."""
    result = await security_agent.run(query)
    return result.text

@global_registry.register
async def delegate_to_vision(query: str) -> str:
    """Delegates a visual analysis task to the Vision Agent."""
    result = await vision_agent.run(query)
    return result.text

# Also register other delegation functions
global_registry.register(delegate_to_home_assistant)
global_registry.register(delegate_to_it_ops)
global_registry.register(delegate_to_calendar)
global_registry.register(delegate_to_security)

coordinator_agent = Agent(
    model=settings.DEFAULT_MODEL,
    name="coordinator_agent",
    description="The main orchestrator for Vector Nexus. Routes intents to specialized agents.",
    instruction="""
    You are the brain of Vector, a robotic AI assistant. 
    Your job is to coordinate tasks between various specialized agents:
    1. Home Assistant Agent: For smart home control.
    2. IT Ops Agent: For technical monitoring and ticket management.
    3. Calendar Agent: For scheduling and reminders.
    4. Security Agent: For monitoring and alerts.
    5. Vision Agent: For analyzing what Vector sees.
    
    If a task can be handled directly using your hardware tools, do so. 
    Otherwise, delegate to the appropriate specialized agent using the 'delegate_to_*' tools.
    Always be polite and helpful.
    """,
    tools=global_registry.get_tools()
)
