import httpx
import logging
from typing import Dict, Any, Optional

logger = logging.getLogger(__name__)

class HomeAssistantClient:
    def __init__(self, url: str, token: str):
        self.url = f"{url.rstrip('/')}/api"
        self.headers = {
            "Authorization": f"Bearer {token}",
            "Content-Type": "application/json",
        }

    async def get_state(self, entity_id: str) -> Dict[str, Any]:
        async with httpx.AsyncClient() as client:
            response = await client.get(f"{self.url}/states/{entity_id}", headers=self.headers)
            response.raise_for_status()
            return response.json()

    async def call_service(self, domain: str, service: str, service_data: Optional[Dict[str, Any]] = None) -> Any:
        async with httpx.AsyncClient() as client:
            response = await client.post(
                f"{self.url}/services/{domain}/{service}",
                headers=self.headers,
                json=service_data or {}
            )
            response.raise_for_status()
            return response.json()

    async def turn_on(self, entity_id: str):
        domain = entity_id.split('.')[0]
        return await self.call_service(domain, "turn_on", {"entity_id": entity_id})

    async def turn_off(self, entity_id: str):
        domain = entity_id.split('.')[0]
        return await self.call_service(domain, "turn_off", {"entity_id": entity_id})
