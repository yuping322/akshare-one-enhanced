"""Compatibility import for the canonical providers.equities.quotes.historical.efinance module."""

import sys

from akshare_one.modules.providers.equities.quotes.historical import efinance as _implementation

sys.modules[__name__] = _implementation
