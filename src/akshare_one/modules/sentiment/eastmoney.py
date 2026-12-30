"""Compatibility import for the canonical providers.sentiment.eastmoney module."""

import sys

from akshare_one.modules.providers.sentiment import eastmoney as _implementation

sys.modules[__name__] = _implementation
