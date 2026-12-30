"""Compatibility import for the canonical providers.funds.etf.eastmoney module."""

import sys

from akshare_one.modules.providers.funds.etf import eastmoney as _implementation

sys.modules[__name__] = _implementation
