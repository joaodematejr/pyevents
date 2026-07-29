def topic_matches(pattern: str, topic: str) -> bool:
    """Return True if `topic` matches the subscription `pattern`.

    The current implementation only supports exact matches: `pattern`
    must be equal to `topic`, segment for segment.
    """
    return pattern == topic
