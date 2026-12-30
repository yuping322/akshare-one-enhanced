"""Compatibility import for the canonical providers.equities.quotes.historical.baostock module."""

import sys

from akshare_one.modules.providers.equities.quotes.historical import baostock as _implementation

sys.modules[__name__] = _implementation
