"""
One table of the case space for the whole suite, instead of one per caller.

`rung2.engine2.Space()` walks the 134,400 cases and builds one bitmask per value
of each attribute. It reads no argument and no state, so every instance is the
same table. On 2026-12-28 the suite was building it 185 times, about a quarter of
all its CPU time, and 25 test modules built it only by being imported.

`share()` makes the first `Space()` of a process build the table and the following
ones copy it. **It touches the tests alone**: `tests/__init__.py` calls it, and
`rung2/engine2.py`, which closed threads call, is left as it was.

What the suite keeps:

  * Each caller still gets an instance of its own, with dictionaries of its own.
    The only thing two instances share is the masks, which are integers. A test
    that wrote into its table would not reach the others.
  * `tests/test_shared_space.py` builds one table the long way, on every run, and
    compares it whole with the copy.
"""

from __future__ import annotations

from rung2 import engine2

# The constructor as rung 2 defines it, for the comparison.
build = engine2.Space.__init__

_kept: dict = {}


def _copy(attributes: dict) -> dict:
    """The instance's attributes, with the two levels of `mask` made anew."""
    copy = dict(attributes)
    copy["mask"] = {a: dict(by_value) for a, by_value in attributes["mask"].items()}
    return copy


def _init(self) -> None:
    if not _kept:
        build(self)
        _kept.update(_copy(vars(self)))
    else:
        vars(self).update(_copy(_kept))


def share() -> None:
    """Idempotent: `build` is read once, when this module is imported."""
    engine2.Space.__init__ = _init
