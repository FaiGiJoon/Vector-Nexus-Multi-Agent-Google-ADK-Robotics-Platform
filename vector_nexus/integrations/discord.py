import httpx
import logging
from typing import Optional

logger = logging.getLogger(__name__)

class DiscordClient:
    def __init__(self, token: str):
        self.token = token
        self.base_url = "https://discord.com/api/v10"
        self.headers = {
            "Authorization": f"Bot {token}",
            "Content-Type": "application/json",
        }

    async def send_message(self, channel_id: str, content: str):
        url = f"{self.base_url}/channels/{channel_id}/messages"
        payload = {"content": content}
        async with httpx.AsyncClient() as client:
            response = await client.post(url, headers=self.headers, json=payload)
            response.raise_for_status()
            return response.json()
