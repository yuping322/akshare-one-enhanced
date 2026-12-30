"""Compatibility import for the canonical providers.equities.fundamentals.performance.baostock module."""

import sys

from akshare_one.modules.providers.equities.fundamentals.performance import baostock as _implementation

sys.modules[__name__] = _implementation
