"""Compatibility import for the canonical providers.funds.lof.eastmoney module."""

import sys

from akshare_one.modules.providers.funds.lof import eastmoney as _implementation

sys.modules[__name__] = _implementation
