"""Compatibility import for the canonical providers.equities.fundamentals.esg.eastmoney module."""

import sys

from akshare_one.modules.providers.equities.fundamentals.esg import eastmoney as _implementation

sys.modules[__name__] = _implementation
