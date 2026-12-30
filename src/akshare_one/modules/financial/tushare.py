"""Compatibility import for the canonical providers.equities.fundamentals.financial.tushare module."""

import sys

from akshare_one.modules.providers.equities.fundamentals.financial import tushare as _implementation

sys.modules[__name__] = _implementation
