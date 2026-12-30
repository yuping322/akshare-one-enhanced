"""Compatibility import for the canonical providers.sectors.industry.eastmoney module."""

import sys

from akshare_one.modules.providers.sectors.industry import eastmoney as _implementation

sys.modules[__name__] = _implementation
