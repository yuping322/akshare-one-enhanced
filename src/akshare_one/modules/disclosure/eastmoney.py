"""Compatibility import for the canonical providers.equities.fundamentals.disclosure.eastmoney module."""

import sys

from akshare_one.modules.providers.equities.fundamentals.disclosure import eastmoney as _implementation

sys.modules[__name__] = _implementation
