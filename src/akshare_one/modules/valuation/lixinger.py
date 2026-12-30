"""Compatibility import for the canonical providers.equities.fundamentals.valuation.lixinger module."""

import sys

from akshare_one.modules.providers.equities.fundamentals.valuation import lixinger as _implementation

sys.modules[__name__] = _implementation
