"""Compatibility import for the canonical providers.equities.fundamentals.performance.eastmoney module."""

import sys

from akshare_one.modules.providers.equities.fundamentals.performance import eastmoney as _implementation

sys.modules[__name__] = _implementation
