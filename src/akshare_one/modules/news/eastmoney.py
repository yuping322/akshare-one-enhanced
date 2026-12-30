"""Compatibility import for the canonical providers.news.eastmoney module."""

import sys

from akshare_one.modules.providers.news import eastmoney as _implementation

sys.modules[__name__] = _implementation
