"""Compatibility import for the canonical providers.equities.quotes.historical.netease module."""

import sys

from akshare_one.modules.providers.equities.quotes.historical import netease as _implementation

sys.modules[__name__] = _implementation
