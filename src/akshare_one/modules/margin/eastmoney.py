"""Compatibility import for the canonical providers.equities.capital.margin.eastmoney module."""

import sys

from akshare_one.modules.providers.equities.capital.margin import eastmoney as _implementation

sys.modules[__name__] = _implementation
