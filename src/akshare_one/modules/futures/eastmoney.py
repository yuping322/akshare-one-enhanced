"""Compatibility import for the canonical providers.derivatives.futures.eastmoney module."""

import sys

from akshare_one.modules.providers.derivatives.futures import eastmoney as _implementation

sys.modules[__name__] = _implementation
