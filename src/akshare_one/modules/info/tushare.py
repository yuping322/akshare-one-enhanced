"""Compatibility import for the canonical providers.equities.fundamentals.info.tushare module."""

import sys

from akshare_one.modules.providers.equities.fundamentals.info import tushare as _implementation

sys.modules[__name__] = _implementation
