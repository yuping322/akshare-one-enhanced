"""Compatibility import for the canonical providers.fixed_income.bonds.base module."""

import sys

from akshare_one.modules.providers.fixed_income.bonds import base as _implementation

sys.modules[__name__] = _implementation
