"""Compatibility import for the canonical providers.equities.fundamentals.disclosure.tushare module."""

import sys

from akshare_one.modules.providers.equities.fundamentals.disclosure import tushare as _implementation

sys.modules[__name__] = _implementation
