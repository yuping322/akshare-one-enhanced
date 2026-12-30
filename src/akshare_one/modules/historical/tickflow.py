"""Compatibility import for the canonical providers.equities.quotes.historical.tickflow module."""

import sys

from akshare_one.modules.providers.equities.quotes.historical import tickflow as _implementation

sys.modules[__name__] = _implementation
