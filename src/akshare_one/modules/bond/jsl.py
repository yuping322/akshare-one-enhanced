"""Compatibility import for the canonical providers.fixed_income.bonds.jsl module."""

import sys

from akshare_one.modules.providers.fixed_income.bonds import jsl as _implementation

sys.modules[__name__] = _implementation
