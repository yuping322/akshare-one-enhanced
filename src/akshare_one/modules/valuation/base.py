"""Compatibility import for the canonical providers.equities.fundamentals.valuation.base module."""

import sys

from akshare_one.modules.providers.equities.fundamentals.valuation import base as _implementation

sys.modules[__name__] = _implementation
