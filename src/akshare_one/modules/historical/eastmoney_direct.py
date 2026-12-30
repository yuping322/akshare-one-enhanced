"""Compatibility import for the canonical providers.equities.quotes.historical.eastmoney_direct module."""

import sys

from akshare_one.modules.providers.equities.quotes.historical import eastmoney_direct as _implementation

sys.modules[__name__] = _implementation
