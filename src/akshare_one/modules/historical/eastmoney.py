"""Compatibility import for the canonical providers.equities.quotes.historical.eastmoney module."""

import sys

from akshare_one.modules.providers.equities.quotes.historical import eastmoney as _implementation

sys.modules[__name__] = _implementation
