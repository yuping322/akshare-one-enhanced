"""Compatibility import for the canonical providers.equities.fundamentals.financial.tickflow module."""

import sys

from akshare_one.modules.providers.equities.fundamentals.financial import tickflow as _implementation

sys.modules[__name__] = _implementation
