"""Compatibility import for the canonical providers.equities.quotes.realtime.tickflow module."""

import sys

from akshare_one.modules.providers.equities.quotes.realtime import tickflow as _implementation

sys.modules[__name__] = _implementation
