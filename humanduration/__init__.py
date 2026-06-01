"""humanduration v0.1.0 — parse human durations into seconds."""
import re

_UNIT = {"h": 3600, "m": 60, "s": 1}


def parse(text: str) -> int:
    """Return the number of seconds in a duration string like '1h30m'.

    v0.1.0 bug: the unit pattern only recognises hours, so the minutes and
    seconds components are dropped. parse("1h30m") -> 3600 (should be 5400).
    """
    total = 0
    for value, unit in re.findall(r"(\d+)(h)", text):  # <-- only 'h'
        total += int(value) * _UNIT[unit]
    return total
