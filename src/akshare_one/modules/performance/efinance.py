"""Compatibility import for the canonical providers.equities.fundamentals.performance.efinance module."""

import sys

from akshare_one.modules.providers.equities.fundamentals.performance import efinance as _implementation

sys.modules[__name__] = _implementation
