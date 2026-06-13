from google.adk.agents.llm_agent import Agent
from vector_nexus.config.settings import settings
from vector_nexus.integrations.ms_graph import MSGraphClient
from typing import Optional

graph_client: Optional[MSGraphClient] = None
if settings.MS_CLIENT_ID and settings.MS_CLIENT_SECRET and settings.MS_TENANT_ID:
    graph_client = MSGraphClient(settings.MS_CLIENT_ID, settings.MS_CLIENT_SECRET, settings.MS_TENANT_ID)

async def get_upcoming_meetings(user_email: str) -> str:
    """Retrieves upcoming meetings for a user from Microsoft 365."""
    if graph_client:
        events = await graph_client.get_calendar_events(user_email)
        return f"User has {len(events)} upcoming meetings."
    return "MS Graph not configured"

async def get_unread_emails(user_email: str) -> str:
    """Retrieves unread emails for a user from Microsoft 365."""
    if graph_client:
        emails = await graph_client.get_unread_emails(user_email)
        return f"User has {len(emails)} unread emails."
    return "MS Graph not configured"

calendar_agent = Agent(
    model=settings.DEFAULT_MODEL,
    name="calendar_agent",
    description="Manages schedules and reminders via Microsoft Graph.",
    instruction="You are Vector's personal assistant for scheduling. Help the user manage their calendar and email notifications.",
    tools=[get_upcoming_meetings, get_unread_emails]
)
