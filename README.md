# pyevents

A lightweight, dependency-free, synchronous publish/subscribe event bus for Python.

## Usage

```python
from pyevents import EventBus

bus = EventBus()

def on_order_created(event):
    print(event.topic, event.payload)

bus.subscribe("orders.created", on_order_created)
bus.publish("orders.created", payload={"id": 1})
```

## API

- `EventBus.subscribe(topic_pattern: str, handler: Callable[[Event], None]) -> None`
  Registers `handler` to be invoked for events published on `topic_pattern`.

- `EventBus.publish(topic: str, payload: Any = None) -> None`
  Delivers an `Event(topic, payload)` to every handler subscribed to a
  matching pattern, in registration order.

## Development

```bash
pip install -e ".[dev]"
pytest
```
