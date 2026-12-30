"""Compatibility import for the canonical providers.equities.fundamentals.performance.lixinger module."""

import sys

from akshare_one.modules.providers.equities.fundamentals.performance import lixinger as _implementation

sys.modules[__name__] = _implementation
