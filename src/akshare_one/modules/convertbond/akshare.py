"""Compatibility import for the canonical providers.fixed_income.convertible_bonds.akshare module."""

import sys

from akshare_one.modules.providers.fixed_income.convertible_bonds import akshare as _implementation

sys.modules[__name__] = _implementation
