from google.adk.agents.llm_agent import Agent
from vector_nexus.config.settings import settings
from vector_nexus.integrations.home_assistant import HomeAssistantClient
from typing import Optional, Dict, Any

ha_client: Optional[HomeAssistantClient] = None

if settings.HA_URL and settings.HA_TOKEN:
    ha_client = HomeAssistantClient(settings.HA_URL, settings.HA_TOKEN)

async def ha_turn_on(entity_id: str) -> str:
    """Turns on a device in Home Assistant."""
    if ha_client:
        await ha_client.turn_on(entity_id)
        return f"Successfully turned on {entity_id}"
    return "Home Assistant not configured"

async def ha_turn_off(entity_id: str) -> str:
    """Turns off a device in Home Assistant."""
    if ha_client:
        await ha_client.turn_off(entity_id)
        return f"Successfully turned off {entity_id}"
    return "Home Assistant not configured"

async def ha_get_state(entity_id: str) -> str:
    """Gets the current state of a device in Home Assistant."""
    if ha_client:
        state = await ha_client.get_state(entity_id)
        return f"State of {entity_id}: {state.get('state')}"
    return "Home Assistant not configured"

async def ha_run_automation(entity_id: str) -> str:
    """Triggers an automation in Home Assistant."""
    if ha_client:
        await ha_client.call_service("automation", "trigger", {"entity_id": entity_id})
        return f"Triggered automation {entity_id}"
    return "Home Assistant not configured"

home_assistant_agent = Agent(
    model=settings.DEFAULT_MODEL,
    name="Home Assistant Agent",
    description="Manages smart home devices and sensors via Home Assistant.",
    instruction="You control the smart home. Use tools to interact with devices and report sensor states.",
    tools=[ha_turn_on, ha_turn_off, ha_get_state, ha_run_automation]
)
