"""Compatibility import for the canonical providers.equities.quotes.realtime.efinance module."""

import sys

from akshare_one.modules.providers.equities.quotes.realtime import efinance as _implementation

sys.modules[__name__] = _implementation
