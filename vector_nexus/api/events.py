import asyncio
import logging
from typing import Callable, Dict, List, Any

logger = logging.getLogger(__name__)

class EventBus:
    def __init__(self):
        self.subscribers: Dict[str, List[Callable]] = {}

    def subscribe(self, event_type: str, callback: Callable):
        if event_type not in self.subscribers:
            self.subscribers[event_type] = []
        self.subscribers[event_type].append(callback)

    async def emit(self, event_type: str, data: Any):
        logger.debug(f"Emitting event {event_type}: {data}")
        if event_type in self.subscribers:
            tasks = [asyncio.create_task(callback(data)) for callback in self.subscribers[event_type]]
            await asyncio.gather(*tasks, return_exceptions=True)

global_bus = EventBus()
