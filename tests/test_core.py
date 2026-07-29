from pyevents import EventBus


def test_subscribe_and_publish_delivers_event():
    received = []
    bus = EventBus()
    bus.subscribe("orders.created", received.append)
    bus.publish("orders.created", payload={"id": 1})
    assert len(received) == 1
    assert received[0].topic == "orders.created"
    assert received[0].payload == {"id": 1}


def test_publish_with_no_subscribers_does_nothing():
    bus = EventBus()
    bus.publish("orders.created", payload={"id": 1})  # should not raise


def test_multiple_handlers_all_called_in_registration_order():
    calls = []
    bus = EventBus()
    bus.subscribe("orders.created", lambda e: calls.append("a"))
    bus.subscribe("orders.created", lambda e: calls.append("b"))
    bus.publish("orders.created")
    assert calls == ["a", "b"]


def test_exact_topic_match_only():
    received = []
    bus = EventBus()
    bus.subscribe("orders.created", received.append)
    bus.publish("orders.updated")
    assert received == []
