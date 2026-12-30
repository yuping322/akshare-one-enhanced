"""Compatibility import for the canonical providers.equities.quotes.historical.tushare module."""

import sys

from akshare_one.modules.providers.equities.quotes.historical import tushare as _implementation

sys.modules[__name__] = _implementation
