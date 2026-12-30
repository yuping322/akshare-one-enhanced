"""Compatibility import for the canonical providers.equities.quotes.realtime.eastmoney module."""

import sys

from akshare_one.modules.providers.equities.quotes.realtime import eastmoney as _implementation

sys.modules[__name__] = _implementation
