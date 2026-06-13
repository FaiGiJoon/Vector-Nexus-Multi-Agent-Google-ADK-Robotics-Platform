import httpx
import logging
from typing import Dict, Any, List

logger = logging.getLogger(__name__)

class MSGraphClient:
    def __init__(self, client_id: str, client_secret: str, tenant_id: str):
        self.client_id = client_id
        self.client_secret = client_secret
        self.tenant_id = tenant_id
        self.token = None

    async def _authenticate(self):
        url = f"https://login.microsoftonline.com/{self.tenant_id}/oauth2/v2.0/token"
        data = {
            "client_id": self.client_id,
            "client_secret": self.client_secret,
            "scope": "https://graph.microsoft.com/.default",
            "grant_type": "client_credentials"
        }
        async with httpx.AsyncClient() as client:
            response = await client.post(url, data=data)
            response.raise_for_status()
            self.token = response.json()["access_token"]

    async def get_calendar_events(self, user_id: str) -> List[Dict[str, Any]]:
        if not self.token:
            await self._authenticate()
        
        url = f"https://graph.microsoft.com/v1.0/users/{user_id}/events"
        headers = {"Authorization": f"Bearer {self.token}"}
        async with httpx.AsyncClient() as client:
            response = await client.get(url, headers=headers)
            response.raise_for_status()
            return response.json().get("value", [])

    async def get_unread_emails(self, user_id: str) -> List[Dict[str, Any]]:
        if not self.token:
            await self._authenticate()
            
        url = f"https://graph.microsoft.com/v1.0/users/{user_id}/messages?$filter=isRead eq false"
        headers = {"Authorization": f"Bearer {self.token}"}
        async with httpx.AsyncClient() as client:
            response = await client.get(url, headers=headers)
            response.raise_for_status()
            return response.json().get("value", [])
