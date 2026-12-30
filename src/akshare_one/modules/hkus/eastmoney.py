"""Compatibility import for the canonical providers.hk_equities.eastmoney module."""

import sys

from akshare_one.modules.providers.hk_equities import eastmoney as _implementation

sys.modules[__name__] = _implementation
