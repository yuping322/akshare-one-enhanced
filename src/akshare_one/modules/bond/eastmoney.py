"""Compatibility import for the canonical providers.fixed_income.bonds.eastmoney module."""

import sys

from akshare_one.modules.providers.fixed_income.bonds import eastmoney as _implementation

sys.modules[__name__] = _implementation
