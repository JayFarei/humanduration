# humanduration

Parse human durations like `1h30m` into seconds.

```python
from humanduration import parse
parse("1h30m")  # -> 5400  (v0.2.0+)
```

> **Heads up:** `v0.1.0` has a bug — it only counts hours and silently drops
> minutes and seconds (`parse("1h30m") -> 3600`). Fixed in `v0.2.0`.
> This repo is an opentraces *Trace Capsule* demonstration dependency: a client's
> failing session is packaged as a replayable capsule that flips reproduces→fixed
> when this library is upgraded v0.1.0 → v0.2.0, with no change to the client's code.
