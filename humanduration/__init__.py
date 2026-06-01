"""humanduration v0.2.0 — parse human durations into seconds."""
import re

_UNIT = {"h": 3600, "m": 60, "s": 1}


def parse(text: str) -> int:
    """Return the number of seconds in a duration string like '1h30m'.

    v0.2.0: recognises hours, minutes and seconds. parse("1h30m") -> 5400.
    """
    total = 0
    for value, unit in re.findall(r"(\d+)([hms])", text):
        total += int(value) * _UNIT[unit]
    return total
