"""Compatibility import for the canonical providers.equities.capital.margin.tushare module."""

import sys

from akshare_one.modules.providers.equities.capital.margin import tushare as _implementation

sys.modules[__name__] = _implementation
