import httpx
import logging
import json
from typing import Dict, Any, List

logger = logging.getLogger(__name__)

class ITopClient:
    def __init__(self, url: str, user: str, password: str):
        self.url = f"{url.rstrip('/')}/webservices/rest.php"
        self.user = user
        self.password = password

    async def query_tickets(self, oql: str) -> List[Dict[str, Any]]:
        payload = {
            "auth_user": self.user,
            "auth_pwd": self.password,
            "json_data": json.dumps({
                "operation": "core/get",
                "class": "UserRequest",
                "key": oql,
                "output_fields": "id,ref,title,status,priority"
            })
        }
        async with httpx.AsyncClient() as client:
            response = await client.post(self.url, data=payload)
            response.raise_for_status()
            data = response.json()
            return data.get("objects", {})

    async def create_ticket(self, title: str, description: str, caller_id: int) -> Dict[str, Any]:
        payload = {
            "auth_user": self.user,
            "auth_pwd": self.password,
            "json_data": json.dumps({
                "operation": "core/create",
                "class": "UserRequest",
                "fields": {
                    "title": title,
                    "description": description,
                    "org_id": 1, # Placeholder
                    "caller_id": caller_id,
                }
            })
        }
        async with httpx.AsyncClient() as client:
            response = await client.post(self.url, data=payload)
            response.raise_for_status()
            return response.json()
