from dataclasses import dataclass
from typing import Any


@dataclass
class Event:
    """A message delivered to subscribers of a matching topic."""

    topic: str
    payload: Any = None
