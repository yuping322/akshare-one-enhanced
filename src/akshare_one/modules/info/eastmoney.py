"""Compatibility import for the canonical providers.equities.fundamentals.info.eastmoney module."""

import sys

from akshare_one.modules.providers.equities.fundamentals.info import eastmoney as _implementation

sys.modules[__name__] = _implementation
