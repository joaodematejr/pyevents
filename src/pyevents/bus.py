from __future__ import annotations

from typing import Any, Callable, List, Tuple

from .matching import topic_matches
from .models import Event


class EventBus:
    """A simple synchronous publish/subscribe event bus."""

    def __init__(self) -> None:
        self._handlers: List[Tuple[str, Callable[[Event], None]]] = []

    def subscribe(self, topic_pattern: str, handler: Callable[[Event], None]) -> None:
        """Register `handler` to be called for events on `topic_pattern`."""
        self._handlers.append((topic_pattern, handler))

    def publish(self, topic: str, payload: Any = None) -> None:
        """Deliver an event with `payload` to every handler subscribed to `topic`."""
        event = Event(topic=topic, payload=payload)
        for pattern, handler in self._handlers:
            if topic_matches(pattern, topic):
                handler(event)
