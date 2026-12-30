"""Compatibility import for the canonical providers.fixed_income.bonds.efinance module."""

import sys

from akshare_one.modules.providers.fixed_income.bonds import efinance as _implementation

sys.modules[__name__] = _implementation
