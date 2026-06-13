from google.adk.agents.llm_agent import Agent
from vector_nexus.config.settings import settings
from vector_nexus.integrations.itop import ITopClient
from typing import Optional

itop_client: Optional[ITopClient] = None
if settings.ITOP_URL and settings.ITOP_USER and settings.ITOP_PASSWORD:
    itop_client = ITopClient(settings.ITOP_URL, settings.ITOP_USER, settings.ITOP_PASSWORD)

async def list_open_tickets() -> str:
    """Lists open tickets from iTop."""
    if itop_client:
        tickets = await itop_client.query_tickets("SELECT UserRequest WHERE status='open'")
        return f"Found {len(tickets)} open tickets."
    return "iTop not configured"

async def create_itop_ticket(title: str, description: str, caller_id: int) -> str:
    """Creates a new support ticket in iTop."""
    if itop_client:
        result = await itop_client.create_ticket(title, description, caller_id)
        return f"Ticket created successfully: {result.get('message')}"
    return "iTop not configured"

async def get_ticket_statistics() -> str:
    """Retrieves high-level ticket statistics from iTop."""
    if itop_client:
        # Simplified mock of statistics
        return "Critical: 2, High: 5, Normal: 12"
    return "iTop not configured"

it_ops_agent = Agent(
    model=settings.DEFAULT_MODEL,
    name="IT Ops Agent",
    description="Monitors IT systems and manages support tickets.",
    instruction="You assist with IT operations. Monitor system status and manage tickets in iTop.",
    tools=[list_open_tickets, create_itop_ticket, get_ticket_statistics]
)
